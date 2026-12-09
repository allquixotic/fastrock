"""Drive the real Win32 popup menu belonging to a fixture process."""
import ctypes
from ctypes import wintypes
import time

# Native menus run a modal Win32 loop. Invoke their real accessibility default
# action from outside that loop; never inject global desktop keystrokes.
def drive_copy_menus(process, evidence, errors, actions=None):
    user32 = ctypes.windll.user32
    class GUIThreadInfo(ctypes.Structure):
        _fields_ = [('size', wintypes.DWORD), ('flags', wintypes.DWORD),
                    ('active', wintypes.HWND), ('focus', wintypes.HWND),
                    ('capture', wintypes.HWND), ('menu_owner', wintypes.HWND),
                    ('move_size', wintypes.HWND), ('caret', wintypes.HWND),
                    ('caret_rect', wintypes.RECT)]
    user32.GetGUIThreadInfo.argtypes = [wintypes.DWORD, ctypes.POINTER(GUIThreadInfo)]
    user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
    user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    user32.IsWindowVisible.argtypes = [wintypes.HWND]
    user32.OpenClipboard.argtypes = [wintypes.HWND]
    class VariantValue(ctypes.Union):
        _fields_ = [('integer', wintypes.LONG), ('pointer', ctypes.c_void_p), ('record', ctypes.c_byte * 16)]
    class Variant(ctypes.Structure):
        _fields_ = [('kind', wintypes.WORD), ('reserved1', wintypes.WORD), ('reserved2', wintypes.WORD), ('reserved3', wintypes.WORD), ('value', VariantValue)]
    ole32 = ctypes.windll.ole32
    oleacc = ctypes.windll.oleacc
    oleacc.AccessibleObjectFromWindow.argtypes = [wintypes.HWND, wintypes.DWORD, ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p)]
    oleacc.AccessibleObjectFromWindow.restype = ctypes.HRESULT
    initialized = ole32.CoInitializeEx(None, 2) >= 0
    user32.SendMessageW.restype = ctypes.c_void_p
    user32.SendMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    user32.GetMenuItemCount.argtypes = [wintypes.HMENU]
    user32.GetMenuStringW.argtypes = [wintypes.HMENU, wintypes.UINT, wintypes.LPWSTR, ctypes.c_int, wintypes.UINT]
    user32.GetMenuState.argtypes = [wintypes.HMENU, wintypes.UINT, wintypes.UINT]
    callback_type = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    user32.EnumWindows.argtypes = [callback_type, wintypes.LPARAM]
    seen = set()
    try:
        while process.poll() is None:
            windows = []
            @callback_type
            def visit(hwnd, _):
                name = ctypes.create_unicode_buffer(256)
                user32.GetClassNameW(hwnd, name, len(name))
                pid = wintypes.DWORD()
                user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
                if name.value == '#32768' and pid.value == process.pid and user32.IsWindowVisible(hwnd):
                    windows.append(hwnd)
                return True
            user32.EnumWindows(visit, 0)
            for hwnd in windows:
                if hwnd in seen:
                    continue
                menu = user32.SendMessageW(hwnd, 0x01E1, 0, 0)  # MN_GETHMENU
                items = []
                for index in range(user32.GetMenuItemCount(menu)):
                    label = ctypes.create_unicode_buffer(256)
                    user32.GetMenuStringW(menu, index, label, len(label), 0x400)
                    items.append(label.value.replace('&', ''))
                if not items or items[0] != 'Copy':
                    continue
                info = GUIThreadInfo(size=ctypes.sizeof(GUIThreadInfo))
                menu_thread = user32.GetWindowThreadProcessId(hwnd, None)
                assert user32.GetGUIThreadInfo(menu_thread, ctypes.byref(info))
                owner = info.menu_owner
                owner_pid = wintypes.DWORD()
                user32.GetWindowThreadProcessId(owner, ctypes.byref(owner_pid))
                assert owner_pid.value == process.pid, 'Copy menu lost GUI ownership'
                action = 'Copy' if actions is None else actions[len(evidence)]
                labels = [item.casefold() for item in items]
                assert action.casefold() in labels, f'{action!r} missing from native menu: {items}'
                index = labels.index(action.casefold())
                assert user32.GetMenuState(menu, index, 0x400) & 3 == 0, f'{action} disabled: {items}'
                # Empty the clipboard so this cannot pass with the Ctrl+C result.
                assert user32.OpenClipboard(None)
                try:
                    assert user32.EmptyClipboard()
                finally:
                    user32.CloseClipboard()
                seen.add(hwnd)
                evidence.append(items)
                interface = ctypes.c_void_p()
                import uuid
                iid = (ctypes.c_byte * 16).from_buffer_copy(uuid.UUID('618736e0-3c3d-11cf-810c-00aa00389b71').bytes_le)
                assert oleacc.AccessibleObjectFromWindow(hwnd, 0xFFFFFFFC, ctypes.byref(iid), ctypes.byref(interface)) >= 0
                try:
                    table = ctypes.cast(interface, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
                    invoke = ctypes.WINFUNCTYPE(ctypes.HRESULT, ctypes.c_void_p, Variant)(table[25])  # IAccessible.accDoDefaultAction
                    child = Variant(kind=3, value=VariantValue(integer=index + 1))  # VT_I4: one-based menu child.
                    assert invoke(interface, child) >= 0
                finally:
                    release = ctypes.WINFUNCTYPE(wintypes.ULONG, ctypes.c_void_p)(table[2])
                    release(interface)
            if not windows:
                seen.clear()  # Win32 may reuse a popup HWND for the next menu.
            time.sleep(.05)
    except Exception as error:
        errors.append(str(error))
    finally:
        if initialized:
            ole32.CoUninitialize()
