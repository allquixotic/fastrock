//! GPT-6.3 Astra shipped after the bundled Goose catalog. Keep the provider's
//! existing endpoint and model IDs, including the scope of Bedrock profiles.
use super::{provider_policy, sessions, speed::Route};
use serde_json::{Value, json};

pub(super) const DIRECT: &str = "gpt-6.3-astra";
pub(super) const MANTLE: &str = "openai.gpt-6.3-astra";
const US: &str = "us.openai.gpt-6.3-astra";
const GLOBAL: &str = "global.openai.gpt-6.3-astra";
pub(super) const EFFORTS: [&str; 5] = ["low", "medium", "high", "xhigh", "max"];

pub(super) fn known_id(model: &str) -> bool {
    matches!(model, DIRECT | MANTLE | US | GLOBAL)
}

pub(super) fn converse(provider: &str, model: &str) -> bool {
    provider == "aws_bedrock" && matches!(model, US | GLOBAL)
}

pub(super) fn supported(provider: &str, model: &str) -> bool {
    known_id(model)
        && match provider {
            "aws_bedrock" => model != DIRECT,
            "openai" => true,
            _ => provider_policy::openai_route(provider).is_some(),
        }
}

fn choices(provider: &str, route: Option<&Route>) -> &'static [&'static str] {
    if provider == "aws_bedrock" {
        return &[US, GLOBAL, MANTLE];
    }
    let Some(route) = route else {
        return if provider == "openai" { &[DIRECT] } else { &[] };
    };
    let Ok(url) = url::Url::parse(&route.url) else {
        return &[];
    };
    match url.host_str() {
        Some("api.openai.com") => &[DIRECT],
        Some(host) if route.bedrock_responses() && host.starts_with("bedrock-runtime.") => {
            &[US, GLOBAL]
        }
        Some("bedrock-mantle.us-east-1.api.aws") if route.bedrock_responses() => &[MANTLE],
        _ => &[],
    }
}

pub(super) fn add_choices(provider: &str, options: &mut [Value]) {
    let Some(model) = options.iter_mut().find(|o| o["id"] == "model") else {
        return;
    };
    let existing = sessions::option_values(model);
    let Some(values) = model["options"].as_array_mut() else {
        return;
    };
    for &id in choices(provider, provider_policy::openai_route(provider).as_ref()) {
        if existing.iter().any(|v| v["value"] == id) {
            continue;
        }
        let name = match id {
            US => "GPT-6.3 Astra (US)",
            GLOBAL => "GPT-6.3 Astra (Global)",
            MANTLE => "GPT-6.3 Astra (Mantle)",
            _ => "GPT-6.3 Astra",
        };
        values.push(json!({"value":id,"name":name}));
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn model_choices_match_routes_and_preserve_existing_entries() {
        let mut options = [json!({"id":"model","currentValue":"other","options":[
            {"value":"other","name":"Other"},{"value":US,"name":"Existing US"}
        ]})];
        add_choices("aws_bedrock", &mut options);
        add_choices("aws_bedrock", &mut options);
        let entries = sessions::option_values(&options[0]);
        assert_eq!(entries.len(), 4);
        assert_eq!(entries[1]["name"], "Existing US");
        assert_eq!(options[0]["currentValue"], "other");
        assert_eq!(choices("openai", None), &[DIRECT]);
        assert!(choices("anthropic", None).is_empty());
        for (host, expected) in [
            ("bedrock-runtime.us-east-1.amazonaws.com", vec![US, GLOBAL]),
            ("bedrock-mantle.us-east-1.api.aws", vec![MANTLE]),
            ("api.openai.com", vec![DIRECT]),
            (
                "bedrock-runtime.us-east-1.amazonaws.com.example.org",
                vec![],
            ),
            ("example.org", vec![]),
        ] {
            let route = Route {
                url: format!("https://{host}"),
                path: "openai/v1/responses".into(),
            };
            assert_eq!(choices("custom", Some(&route)), expected);
            assert!(!route.ultrafast(US));
        }
    }
}
