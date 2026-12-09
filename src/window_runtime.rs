//! Small, version-pinned Slint bridge. Keep internal APIs confined here.
//! Slint exposes link clicks, but not glyph hit-testing or full-frame invalidation.
use std::ops::ControlFlow;

use i_slint_core::item_tree::ItemRc;
use i_slint_core::item_tree::ParentItemTraversalMode;
use i_slint_core::items::StyledTextItem;
use i_slint_core::lengths::LogicalPoint;
use i_slint_core::lengths::LogicalRect;
use i_slint_core::lengths::LogicalSize;
use i_slint_core::lengths::ScaleFactor;
use i_slint_core::window::WindowInner;

/// Stable identity for the lifetime of a native Slint window. The UI registry
/// is cleared before controllers are dropped.
pub(crate) fn identity(window: &slint::Window) -> usize {
    WindowInner::from_pub(window) as *const WindowInner as usize
}

/// Repaint lost pixels even when the presentation surface claims it retained them.
/// Called before a Windows redraw, without requesting another frame.
#[cfg(test)]
pub(crate) fn invalidate_frame(window: &slint::Window) {
    let inner = WindowInner::from_pub(window);
    let size = window.size().to_logical(window.scale_factor());
    let rect = LogicalRect::new(
        LogicalPoint::default(),
        LogicalSize::new(size.width, size.height),
    );
    inner
        .window_adapter()
        .renderer()
        .mark_dirty_region(rect.into());
}

/// Test the shaped glyphs, using the same layout as StyledText's left-click handler.
/// Only materialized, visible rows are visited; no history or layout cache is retained.
pub(crate) fn link_at(window: &slint::Window, x: f32, y: f32) -> Option<String> {
    // A point query must not subscribe the hover callback to the whole scene
    // (including its own tooltip). Such a dependency restarts the hover timer
    // when the tooltip appears. Discard query dependencies on return.
    let tracker = std::pin::pin!(i_slint_core::properties::PropertyTracker::<false>::default());
    tracker
        .as_ref()
        .evaluate_as_dependency_root(|| link_at_inner(window, x, y))
}

fn link_at_inner(window: &slint::Window, x: f32, y: f32) -> Option<String> {
    let inner = WindowInner::from_pub(window);
    let root = ItemRc::new_root(inner.try_component()?);
    let point = LogicalPoint::new(x, y);
    let scale = ScaleFactor::new(window.scale_factor());
    root.visit_descendants(|item| {
        let Some(text) = item.downcast::<StyledTextItem>() else {
            return ControlFlow::Continue(());
        };
        if !contains_visible_point(item, point) {
            return ControlFlow::Continue(());
        }
        let geo = item.geometry();
        let origin = item.map_to_window(geo.origin);
        let local = point - origin.to_vector();
        let text = text.as_pin_ref();
        match i_slint_core::textlayout::sharedparley::link_under_cursor(
            scale,
            text,
            item,
            LogicalSize::from_lengths(text.width(), text.height()),
            local * scale,
            window,
            None,
        ) {
            Some(link) => ControlFlow::Break(link),
            None => ControlFlow::Continue(()),
        }
    })
}

fn contains_visible_point(item: &ItemRc, point: LogicalPoint) -> bool {
    if !item.is_visible() || !window_rect(item).contains(point) {
        return false;
    }
    let mut parent = item.parent_item(ParentItemTraversalMode::StopAtPopups);
    while let Some(ancestor) = parent {
        if ancestor.borrow().as_ref().clips_children() && !window_rect(&ancestor).contains(point) {
            return false;
        }
        parent = ancestor.parent_item(ParentItemTraversalMode::StopAtPopups);
    }
    true
}

fn window_rect(item: &ItemRc) -> LogicalRect {
    let geo = item.geometry();
    LogicalRect::new(item.map_to_window(geo.origin), geo.size)
}

#[cfg(test)]
mod tests {
    use super::*;
    use slint::ComponentHandle;
    use slint::Rgb8Pixel;
    use slint::platform::Platform;
    use slint::platform::WindowAdapter;
    use slint::platform::software_renderer::{MinimalSoftwareWindow, RepaintBufferType};
    use std::rc::Rc;

    slint::slint! {
        export component LinkScene inherits Window {
            width: 320px;
            height: 200px;
            background: #f2f2f2;
            in property <color> patch-color: #cc0000;
            in property <length> clip-height: 135px;
            Rectangle { x: 270px; y: 150px; width: 20px; height: 20px; background: root.patch-color; }
            Rectangle {
                x: 10px; y: 10px; width: 150px; height: root.clip-height;
                background: #cceeff;
                clip: true;
                StyledText {
                    x: 5px; y: 5px; width: 100px; height: 150px;
                    default-font-size: 16px;
                    text: @markdown("[wrap wrap wrap wrap wrap wrap wrap wrap](https://example.com/a?b=1) plain [file](file:///tmp/a%20b.txt#L7)");
                }
            }
        }
    }

    struct Backend(Rc<MinimalSoftwareWindow>);
    impl Platform for Backend {
        fn create_window_adapter(&self) -> Result<Rc<dyn WindowAdapter>, slint::PlatformError> {
            Ok(self.0.clone())
        }
    }

    #[test]
    fn v1_v2_v3_scroll_surface_loss_and_wrapped_link_hits() -> anyhow::Result<()> {
        let window = MinimalSoftwareWindow::new(RepaintBufferType::ReusedBuffer);
        slint::platform::set_platform(Box::new(Backend(window.clone())))?;
        let scene = LinkScene::new()?;
        scene.window().set_size(slint::PhysicalSize::new(320, 200));
        scene.show()?;
        slint::platform::update_timers_and_animations();
        let mut pixels = vec![Rgb8Pixel::default(); 320 * 200];
        window.draw_if_needed(|renderer| {
            renderer.render(&mut pixels, 320);
        });
        let expected = pixels.clone();
        assert!(expected.iter().any(|p| p.r > 0));
        // Model an RDP surface losing pixels while the renderer claims reuse.
        pixels.fill(Rgb8Pixel::default());
        window.request_redraw();
        window.draw_if_needed(|renderer| {
            renderer.render(&mut pixels, 320);
        });
        assert_ne!(
            pixels, expected,
            "baseline must reproduce retained-buffer loss"
        );
        invalidate_frame(scene.window());
        window.request_redraw();
        window.draw_if_needed(|renderer| {
            renderer.render(&mut pixels, 320);
        });
        assert_eq!(pixels, expected, "full invalidation must repair all pixels");
        assert!(!window.draw_if_needed(|_| panic!("idle must not poll repaint")));

        // V31: private raster storage survives a falsely retained RDP surface.
        // The next redraw copies the whole frame while rasterizing zero pixels.
        let mut retained = i_slint_backend_winit::retained_buffer::RetainedBuffer::default();
        let (storage, changed) = retained.prepare(320, 200);
        assert!(changed);
        storage.copy_from_slice(&pixels);
        pixels.fill(Rgb8Pixel::default());
        window.request_redraw();
        window.draw_if_needed(|renderer| {
            let (storage, changed) = retained.prepare(320, 200);
            assert!(!changed);
            let damage = renderer.render(storage, 320);
            assert_eq!(
                damage
                    .iter()
                    .map(|(_, size)| u64::from(size.width) * u64::from(size.height))
                    .sum::<u64>(),
                0,
                "unchanged content must not rerasterize"
            );
        });
        retained.present_to(&mut pixels);
        assert_eq!(
            pixels, expected,
            "RDP presentation loss must recover from private pixels"
        );
        assert!(!window.draw_if_needed(|_| panic!("retained presentation must not poll")));
        scene.set_patch_color(slint::Color::from_rgb_u8(0, 220, 0));
        window.request_redraw();
        window.draw_if_needed(|renderer| {
            let (storage, _) = retained.prepare(320, 200);
            let damage = renderer.render(storage, 320);
            let area: u32 = damage
                .iter()
                .map(|(_, size)| size.width * size.height)
                .sum();
            assert!(
                area > 0 && area < 320 * 200 / 4,
                "small change must retain partial rendering: {area}"
            );
        });
        pixels.fill(Rgb8Pixel::default());
        retained.present_to(&mut pixels);
        assert_eq!(pixels[160 * 320 + 280], Rgb8Pixel { r: 0, g: 220, b: 0 });
        assert_eq!(
            pixels[0], expected[0],
            "unchanged presentation pixels restored too"
        );
        assert!(
            retained.prepare(200, 320).1,
            "equal-area resize changes row stride"
        );
        assert!(
            retained.prepare(640, 400).1,
            "size change needs full rasterization"
        );

        let mut link_rows = std::collections::HashSet::new();
        let mut file_hit = None;
        for y in (15..145).step_by(2) {
            for x in (15..115).step_by(2) {
                if let Some(url) = link_at(scene.window(), x as f32, y as f32) {
                    match url.as_str() {
                        "https://example.com/a?b=1" => {
                            link_rows.insert(y / 20);
                        }
                        "file:///tmp/a%20b.txt#L7" => file_hit = Some((x as f32, y as f32)),
                        _ => panic!("unexpected glyph destination: {url}"),
                    }
                }
            }
        }
        assert!(link_rows.len() >= 2, "hit wrapped link on multiple lines");
        let (file_x, file_y) = file_hit.expect("hit the adjacent file link");
        // Clip the measured glyph regardless of the platform font's line height.
        scene.set_clip_height(file_y - 10.0 - 1.0);
        assert_eq!(
            link_at(scene.window(), file_x, file_y),
            None,
            "clipped glyphs must not hit"
        );
        assert_eq!(link_at(scene.window(), 250.0, 20.0), None);
        // V9: selecting rich text must paint the actual wrapped glyph range,
        // with cursor hit-testing using the very same layout as links.
        let inner = WindowInner::from_pub(scene.window());
        let root = ItemRc::new_root(inner.try_component().unwrap());
        root.visit_descendants::<()>(|item| {
            let Some(text) = item.downcast::<StyledTextItem>() else {
                return ControlFlow::Continue(());
            };
            let text = text.as_pin_ref();
            text.selection_anchor.set(0);
            text.selection_cursor.set(30);
            text.selection_background
                .set(slint::Color::from_rgb_u8(250, 0, 220));
            text.selection_foreground
                .set(slint::Color::from_rgb_u8(255, 255, 255));
            let (index, caret) = i_slint_core::textlayout::sharedparley::rich_text_cursor(
                ScaleFactor::new(scene.window().scale_factor()),
                text,
                item,
                LogicalPoint::default(),
                Some(10),
                scene.window(),
            );
            assert_eq!(index, 10);
            assert!(caret.height() > 0.0);
            let (_, first) = i_slint_core::textlayout::sharedparley::rich_text_cursor(
                ScaleFactor::new(scene.window().scale_factor()),
                text,
                item,
                LogicalPoint::default(),
                Some(0),
                scene.window(),
            );
            assert_ne!(
                caret.origin, first.origin,
                "rich cursor must advance beyond byte zero"
            );
            let (hit, _) = i_slint_core::textlayout::sharedparley::rich_text_cursor(
                ScaleFactor::new(scene.window().scale_factor()),
                text,
                item,
                LogicalPoint::new(caret.min_x() + 0.1, caret.min_y() + caret.height() / 2.0),
                None,
                scene.window(),
            );
            assert_eq!(hit, 10, "rich glyph hit must round-trip its byte offset");
            ControlFlow::Continue(())
        });
        window.request_redraw();
        window.draw_if_needed(|renderer| {
            renderer.render(&mut pixels, 320);
        });
        assert_ne!(pixels, expected, "selection must invalidate rich text");
        assert!(
            pixels.iter().any(|p| p.r == 250 && p.g == 0 && p.b == 220),
            "selection must draw its background"
        );
        assert_eq!(
            link_at(scene.window(), file_x, file_y),
            None,
            "selection preserves clipping"
        );
        scene.hide()?;
        drop(scene);

        let app = crate::ui::MainWindow::new()?;
        let state = app.global::<crate::ui::AppState>();
        state.set_has_active_tab(true);
        state.set_active_kind(crate::ui::TabKindCode::Thread);
        state.set_server_status("ready".into());
        state.set_sidebar_visible(false);
        state.set_info_visible(false);
        let transcript = app.global::<crate::ui::TranscriptState>();
        transcript.on_link_destination(crate::ui_thread::scoped_callback!(|url| url));
        let rows: Vec<_> = (0..40)
            .map(|i| crate::ui::BlockData {
                id: format!("row{i}").into(),
                kind: 0,
                message: true,
                rich: slint::StyledText::from_plain_text(
                    &"variable height text ".repeat(8 + i % 5),
                ),
                ..Default::default()
            })
            .collect();
        let model = Rc::new(slint::VecModel::from(rows));
        transcript.set_blocks(model.clone().into());
        app.window().set_size(slint::PhysicalSize::new(800, 600));
        app.show()?;
        let mut pixels = vec![Rgb8Pixel::default(); 800 * 600];
        for _ in 0..8 {
            slint::platform::update_timers_and_animations();
            window.draw_if_needed(|renderer| {
                renderer.render(&mut pixels, 800);
            });
        }
        for i in 40..45 {
            model.push(crate::ui::BlockData {
                id: format!("stream{i}").into(),
                kind: 0,
                message: true,
                rich: slint::StyledText::from_plain_text(&"streamed text ".repeat(10)),
                ..Default::default()
            });
            for _ in 0..8 {
                slint::platform::update_timers_and_animations();
                window.draw_if_needed(|renderer| {
                    renderer.render(&mut pixels, 800);
                });
            }
            assert!(
                transcript.get_follow_tail(),
                "virtual-height updates preserve live tail following"
            );
        }
        let before = transcript.get_scroll_y();
        assert!(before < -100.0, "start at latest message: {before}");
        assert!(
            transcript.get_follow_tail(),
            "initial layout preserves tail following"
        );
        let rect = transcript.get_viewport();
        app.window()
            .dispatch_event(slint::platform::WindowEvent::PointerScrolled {
                position: slint::LogicalPosition::new(rect.x + 40.0, rect.y + 40.0),
                delta_x: 0.0,
                delta_y: 10.0,
            });
        for _ in 0..8 {
            slint::platform::update_timers_and_animations();
            window.draw_if_needed(|renderer| {
                renderer.render(&mut pixels, 800);
            });
        }
        assert!(
            !transcript.get_follow_tail(),
            "small idle wheel must detach"
        );
        assert!(
            transcript.get_scroll_y() > before + 1.0,
            "upward scroll must persist"
        );
        let weak = app.as_weak();
        transcript.on_link_at(crate::ui_thread::scoped_callback!(move |x, y| {
            let result = weak
                .upgrade()
                .and_then(|app| link_at(app.window(), x, y))
                .unwrap_or_default();
            result.into()
        }));
        transcript.set_blocks(
            Rc::new(slint::VecModel::from(vec![crate::ui::BlockData {
                id: "link".into(),
                kind: 0,
                message: true,
                rich: slint::StyledText::from_markdown("[website](https://example.com/a?b=1)")?,
                ..Default::default()
            }]))
            .into(),
        );
        transcript.set_scroll_top_request(1);
        for _ in 0..8 {
            slint::platform::update_timers_and_animations();
            window.draw_if_needed(|renderer| {
                renderer.render(&mut pixels, 800);
            });
        }
        let mut hit = None;
        'scan: for y in (rect.y as i32..(rect.y + rect.height) as i32).step_by(4) {
            for x in (rect.x as i32..(rect.x + rect.width) as i32).step_by(4) {
                if link_at(app.window(), x as f32, y as f32).is_some() {
                    hit = Some(slint::LogicalPosition::new(x as f32, y as f32));
                    break 'scan;
                }
            }
        }
        let hit = hit.expect("visible hyperlink glyph");
        let hit = slint::LogicalPosition::new(hit.x + 12.0, hit.y + 8.0);
        assert!(link_at(app.window(), hit.x, hit.y).is_some());
        // A right press must populate the menu even before the first hover.
        let button = slint::platform::PointerEventButton::Right;
        app.window()
            .dispatch_event(slint::platform::WindowEvent::PointerPressed {
                position: hit,
                button,
            });
        app.window()
            .dispatch_event(slint::platform::WindowEvent::PointerReleased {
                position: hit,
                button,
            });
        slint::platform::update_timers_and_animations();
        let inner = WindowInner::from_pub(app.window());
        let popup = inner
            .active_popups()
            .last()
            .expect("conversation context menu")
            .component
            .clone();
        let copy_link = ItemRc::new_root(popup).visit_descendants(|item| {
            use i_slint_core::items::{ComplexText, SimpleText};
            let label = item
                .downcast::<SimpleText>()
                .map(|t| t.as_pin_ref().text())
                .or_else(|| {
                    item.downcast::<ComplexText>()
                        .map(|t| t.as_pin_ref().text())
                });
            if label.as_deref() == Some("Copy Link") {
                ControlFlow::Break(())
            } else {
                ControlFlow::Continue(())
            }
        });
        assert!(
            copy_link.is_some(),
            "right-clicked glyph must offer Copy Link"
        );
        inner.close_all_popups();
        app.window()
            .dispatch_event(slint::platform::WindowEvent::PointerMoved { position: hit });
        slint::platform::update_timers_and_animations();
        std::thread::sleep(std::time::Duration::from_millis(350));
        slint::platform::update_timers_and_animations();
        app.window()
            .dispatch_event(slint::platform::WindowEvent::PointerMoved {
                position: slint::LogicalPosition::new(hit.x + 1.0, hit.y),
            });
        slint::platform::update_timers_and_animations();
        std::thread::sleep(std::time::Duration::from_millis(350));
        slint::platform::update_timers_and_animations();
        assert!(
            !transcript.get_link_hover_visible(),
            "movement resets the stationary-hover delay"
        );
        std::thread::sleep(std::time::Duration::from_millis(250));
        slint::platform::update_timers_and_animations();
        assert!(
            transcript.get_link_hover_visible(),
            "stationary hover shows destination"
        );
        assert_eq!(
            transcript.get_link_hover_text(),
            "https://example.com/a?b=1"
        );
        app.window()
            .dispatch_event(slint::platform::WindowEvent::PointerMoved {
                position: slint::LogicalPosition::new(hit.x + 2.0, hit.y),
            });
        assert!(
            !transcript.get_link_hover_visible(),
            "even movement within link dismisses tooltip"
        );
        app.hide()?;
        Ok(())
    }
}

/// Slint 1.19.1 keeps a hidden top-level window even when Explorer has no
/// taskbar. Check the actual notification icon before hiding the last window.
#[cfg(windows)]
pub(crate) fn native_tray_registered() -> bool {
    use windows_sys::Win32::{
        System::Threading::GetCurrentProcessId,
        UI::{
            Shell::{NOTIFYICONIDENTIFIER, Shell_NotifyIconGetRect},
            WindowsAndMessaging::{FindWindowExW, GetWindowThreadProcessId},
        },
    };
    let class: Vec<u16> = "SlintSystemTrayWindow\0".encode_utf16().collect();
    let mut after = std::ptr::null_mut();
    loop {
        let window = unsafe {
            FindWindowExW(
                std::ptr::null_mut(),
                after,
                class.as_ptr(),
                std::ptr::null(),
            )
        };
        if window.is_null() {
            return false;
        }
        let mut pid = 0;
        unsafe {
            GetWindowThreadProcessId(window, &mut pid);
        }
        if pid == unsafe { GetCurrentProcessId() } {
            // The pinned Slint Windows backend registers TRAY_UID (1) by HWND.
            let icon = NOTIFYICONIDENTIFIER {
                cbSize: std::mem::size_of::<NOTIFYICONIDENTIFIER>() as u32,
                hWnd: window,
                uID: 1,
                ..Default::default()
            };
            if unsafe { Shell_NotifyIconGetRect(&icon, &mut Default::default()) } >= 0 {
                return true;
            }
        }
        after = window;
    }
}
