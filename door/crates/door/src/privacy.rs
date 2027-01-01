//! A script-free privacy notice for each static site. Its recorder setting also
//! controls what the visitor reads here.

use http::header::{CACHE_CONTROL, CONTENT_TYPE, HeaderValue};
use http::{Response, StatusCode};

use crate::record::{Body, full};

pub const PATH: &str = "/-/privacy";

fn escape(text: &str) -> String {
    let mut out = String::with_capacity(text.len());
    for c in text.chars() {
        match c {
            '&' => out.push_str("&amp;"),
            '<' => out.push_str("&lt;"),
            '>' => out.push_str("&gt;"),
            '"' => out.push_str("&quot;"),
            '\'' => out.push_str("&#39;"),
            other => out.push(other),
        }
    }
    out
}

const HAND: &str = r#"
<p>I record how you move your mouse or finger, where you click or tap, and how you scroll. The recorder doesn’t capture your screen or the text you type.</p>
<p>I can replay those movements for <strong>30 days</strong>. Then I delete the recording. I keep measurements such as how far you scrolled and my estimate of whether the visit came from a person.</p>"#;

const ORDERS: &str = r#"
<p>If you order a book, Stripe processes your payment. I use your order details only to ship your book.</p>"#;

const ADAPT: &str = r#"
<p>If you use the adaptation box at the bottom of a calculator, the numbers on the page and the note you type are sent to Cloudflare and an AI model to adapt the view. Uploaded files stay on your device. I scrub obvious contact details and keep those notes and interaction trails for <strong>30 days</strong> to improve the calculators, then delete them.</p>"#;

const JOINS: &str = r#"
<p>Pages here may show a quiet, read-only broadcast of coarse region-and-minute “Join the Discussion” presses from <a href="https://truce.net/joins">truce.net</a>, relayed through this server so your browser never contacts truce.net directly (locations via <a href="https://db-ip.com">DB-IP</a>).</p>"#;

pub fn html(host: &str, hand: bool, joins: bool) -> String {
    let orders = match host {
        "politeconfessions.com" | "shortbigwords.com" => ORDERS,
        _ => "",
    };
    let adapt = match host {
        "howmuchshouldichargefor.com" | "howmuchshouldichargefor.derekbreden.com" => ADAPT,
        _ => "",
    };
    let host = escape(host);
    let hand = if hand { HAND } else { "" };
    let joins = if joins { JOINS } else { "" };
    format!(
        r#"<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<meta name="color-scheme" content="light dark">
<title>Privacy · {host}</title>
<style>
body{{margin:0;font:18px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;color:CanvasText;background:Canvas}}
main{{max-width:37rem;margin:0 auto;padding:clamp(1.5rem,6vw,4rem) 1.25rem}}
h1{{font-size:2rem;line-height:1.15;letter-spacing:-.025em;margin:1.5rem 0 1rem}}
p{{margin:1rem 0}}
a{{color:LinkText;text-underline-offset:.15em;overflow-wrap:anywhere}}
footer{{margin-top:2rem;padding-top:1rem;border-top:1px solid #8886}}
nav,footer{{font-size:.9rem}}
</style>
</head>
<body>
<main>
<nav><a href="/">&larr; {host}</a></nav>
<h1>Privacy</h1>
<p>I count visits to this site and try to distinguish people from automated software.</p>
{hand}
<p>I keep a record of what you visit here and when, the browser you use, and the approximate location associated with your IP address. I also keep part of that address and details about your connection.</p>
<p>I store these records on my servers and with Cloudflare. I don’t sell them or use them for advertising.</p>
{orders}
{adapt}
{joins}
<footer><a href="https://github.com/derekbreden/derekbreden.com/tree/main/door#what-gets-recorded">Technical details</a> · <a href="mailto:derekbreden@gmail.com">Contact Derek</a></footer>
</main>
</body>
</html>
"#
    )
}

pub fn respond(host: &str, hand: bool, joins: bool) -> Response<Body> {
    let mut response = Response::new(full(html(host, hand, joins)));
    *response.status_mut() = StatusCode::OK;
    let headers = response.headers_mut();
    headers.insert(
        CONTENT_TYPE,
        HeaderValue::from_static("text/html; charset=utf-8"),
    );
    headers.insert(
        CACHE_CONTROL,
        HeaderValue::from_static("public, max-age=3600"),
    );
    response
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_page_names_the_site_and_loads_nothing() {
        for hand in [false, true] {
            for joins in [false, true] {
                let page = html("books.example", hand, joins);
                assert!(page.contains("<title>Privacy · books.example</title>"));
                assert!(page.contains("approximate location associated with your IP address"));
                assert!(page.contains("#what-gets-recorded"));
                assert!(!page.contains("Stripe"));
                assert_eq!(page.contains("truce.net/joins"), joins);
                for load in [
                    "<script", "<link", "<img", "<iframe", "@import", "url(", " src=",
                ] {
                    assert!(
                        !page.contains(load),
                        "the page must not load anything: {load}"
                    );
                }
            }
        }
    }

    #[test]
    fn the_recorder_is_described_only_where_pages_load_it() {
        let with = html("books.example", true, true);
        assert!(with.contains("replay those movements"));
        assert!(with.contains("the text you type"));
        assert!(with.contains("30 days</strong>. Then I delete the recording"));
        assert_eq!(door_record::hand::RETENTION_US, 30 * 86_400_000_000);
        let without = html("books.example", false, false);
        assert!(!without.contains("replay") && !without.contains("scroll"));
        assert!(!without.contains("{hand}") && !with.contains("{hand}"));
        assert!(!without.contains("{joins}") && !with.contains("{joins}"));
    }

    #[test]
    fn shops_describe_orders_independently_of_the_recorder() {
        let config = crate::config::Config::load(None).unwrap();
        for (name, recorder) in [
            ("shortbigwords.com", false),
            ("politeconfessions.com", true),
        ] {
            let site = config
                .sites
                .iter()
                .find(|s| s.hosts.iter().any(|host| host == name))
                .unwrap();
            assert_eq!(site.hand.unwrap_or(true), recorder);
            let page = html(name, recorder, site.joins.unwrap_or(true));
            assert_eq!(page.contains("replay"), recorder);
            assert!(page.contains("Stripe"));
            assert!(page.contains("truce.net/joins"));
        }
        let abrleth = config
            .sites
            .iter()
            .find(|s| s.hosts.iter().any(|host| host == "abrleth.com"))
            .unwrap();
        assert_eq!(abrleth.joins, Some(false));
        assert!(!html("abrleth.com", false, false).contains("truce.net/joins"));
    }

    #[test]
    fn pricing_site_describes_optional_adaptation_box() {
        let page = html("howmuchshouldichargefor.com", false, true);
        assert!(page.contains("adaptation box at the bottom"));
        assert!(page.contains("Uploaded files stay on your device"));
        assert!(page.contains("30 days</strong>"));
        let other = html("derekbreden.com", true, true);
        assert!(!other.contains("adaptation box"));
    }

    #[test]
    fn a_host_cannot_inject_markup() {
        let page = html("<script>alert(1)</script>\"'&", true, true);
        assert!(!page.contains("<script>"));
        assert!(page.contains("&lt;script&gt;alert(1)&lt;/script&gt;&quot;&#39;&amp;"));
    }

    #[test]
    fn it_is_answered_as_a_cacheable_html_page() {
        let response = respond("books.example", true, true);
        assert_eq!(response.status(), StatusCode::OK);
        assert_eq!(
            response.headers().get(CONTENT_TYPE).unwrap(),
            "text/html; charset=utf-8"
        );
        assert!(response.headers().contains_key(CACHE_CONTROL));
        assert_eq!(PATH, "/-/privacy");
    }
}
