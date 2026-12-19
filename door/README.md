# door

One Rust program that answers for a set of websites, records connections and requests,
and serves a private analysis site over those records.

Visitors connect straight to the machines running it. Door sees the client's first TCP packet,
the TLS hello before anything is negotiated, the HTTP/2 preface and how many bytes the client
acknowledged.

## What gets recorded

Door writes a [JSON record](crates/door-record/src/lib.rs) for each request when the
response ends and another when the connection closes.

- **Each request** includes the time, method, host, path, query, HTTP version and headers
  (including browser, languages and referrer). Door records the response status and headers,
  byte counts, timing and whether the transfer finished. It replaces cookie and authorization
  header values with their lengths and redacts sign-in queries under `/-/auth/`. Other URLs
  can contain personal information.
- **The approximate location associated with the IP address** comes from local DB-IP files.
  Door keeps country, region, city, city coordinates, time zone and network owner when
  available. It doesn't ask the browser for the device's location.
- **Each connection** has an ID, address block, port, duration, request count and counters
  for round-trip time, retransmits, bytes acknowledged and delivery rate. When available,
  Door records the first packet's TTL, window and TCP options, TLS offers and negotiated
  settings, JA3 and JA4 fingerprints, and HTTP/2 settings, window update and priorities.

### Movement and scrolling

Door adds a [recorder](crates/door/src/hand.js) to static HTML by default. A site can turn it
off with `hand = false` in [the configuration](config/door.toml). The site's `/-/privacy`
notice reflects that setting and runs no scripts. Door sets no cookies on public static
sites. The recorder keeps a random ID in memory for one view and sends
[timed reports](crates/door-record/src/hand.rs) to `/-/hand` on the same site.

- The path, window size, document height, scroll position, changes in visibility, whether
  the view is in a frame and whether the browser reports automation.
- Mouse and pen movements, button presses and releases, touch positions and counts,
  wheel movements, scrolling and window resizing. The browser flags events made by a script.
- Space, Page Up, Page Down, Home, End and the arrow keys outside form fields and editable
  text. The recorder captures neither typed text nor screen images.

### Storage and replay

Door writes batches to disk, uploads them compressed to Cloudflare R2 and removes the
uploaded files from disk. Each machine builds a local SQLite analysis database from R2.
The private analysis site can replay the pointer or finger path and show a scroll timeline.

Replay expires **30 days after the first piece of a recording arrives**. On the next
analysis poll, [Door deletes the raw events](crates/door-analysis/src/retention.rs) from
SQLite and replaces them in R2 with the recording's summary. Failed updates are retried on
later polls. Request and connection records, the classification and measurements such as
input counts, distance travelled, time visible and scroll depth have no automatic expiry.

## Who is a person

A user agent is a line of text anyone can send, so it decides nothing here. Everything that
says it is a browser is sorted by what it did:

| It is | When |
| --- | --- |
| A person | A page of its visit recorded a hand: the pointer moved, a button or a scroll key was pressed, a finger touched, or the wheel turned |
| A browser, no hand seen | It connects like the browser it names, or a page of it ran, and nothing above was recorded. A reader who looked and left, or software that never touched the page |
| An automated browser | Its browser said software was driving it, or its pointer events were a script's |
| A pretender | It connects like something else: Go's, Rust's or OpenSSL's hello under Chrome's name, or one browser engine under another's name |

The server applies [the test for a hand](crates/door-analysis/src/hand.rs). Rebuilding the
database applies the current test to recordings still available. For expired recordings it
restores the saved measurements and verdict.

A connection is recognised as a browser engine's by what only that engine sends in its TLS
hello and its HTTP/2 opening (`door_analysis::shape`), not by a list of known fingerprints, so
a new browser version is still recognised. A handshake that took far longer than the
connection's round trip came through a proxy or relay, and is marked so.

## A visitor's address is not kept

Door uses the full IP address while the visitor is connected. Its connection records
keep the network block and the results of the lookups below.

| The address is needed for | What a record holds instead |
| --- | --- |
| Location and network owner | The answers, looked up when the connection arrives |
| Telling a real crawler from an impostor | The verdict, from the address lists Google, OpenAI, Anthropic and others publish |
| Grouping requests into visits | A daily keyed hash of the IP address, browser's user agent and site. Connection records use a separate hash of the address alone. |
| Re-sorting old traffic when location data or crawler lists improve | The address block (`/24` for IPv4, `/40` for IPv6) |

Door discards the first packet's headers because their checksums depend on the full address.
It shortens addresses in forwarding headers to their blocks. If a connection sends non-TLS
data to the TLS port, Door keeps up to 64 initial bytes, shortening any addresses it recognises.

The machines rotate the shared key at 09:00 UTC and delete the old key. A returning visitor
counts again on the next day. Other details can still connect records across days. For example,
a tab left open across the key change keeps its recording ID.

## How it runs

```
visitors ──▶ health-checked DNS ──▶ machines running door ──▶ object storage (records)
                                          │
                                          └─▶ private analysis site, signed in with a passkey
```

- Machines hold no state that matters. A lost machine is replaced by a new one.
- Certificates come from Let's Encrypt, are renewed by the program, and are shared between
  machines through object storage, sealed with a key only the machines hold.
- Static sites are kept in step with their GitHub repositories and served the way GitHub Pages
  serves them.
- Old `derekbreden.github.io/<project>/` links forward here. Each project page's repository
  names its address to GitHub Pages: a `CNAME` file where Pages publishes a branch, the
  custom-domain setting where a workflow publishes. GitHub answers the old address with a
  redirect to that name. Its "DNS check unsuccessful" warning on those settings is expected,
  because the names point at these machines and not at GitHub.
- Every push to `main` is built and released by GitHub Actions. One machine takes a new build
  first; the others follow once it has run healthily for ten minutes.

## Layout

[`AGENTS.md`](../AGENTS.md) lists the crates and the rules for working in them.
[`config/door.toml`](config/door.toml) is what the machines run. [`deploy/`](deploy) holds the
systemd units and first-boot setup, and [`ops/`](ops) the scripts that create machines and DNS
records.

## Commands

```sh
door serve --config /etc/door/door.toml         # run the server
door self-update --config /etc/door/door.toml   # install the latest release (exit 10 if it did)
door issue --config door.toml NAME...           # issue a certificate by DNS before a hostname moves here
door check --config door.toml                   # validate a configuration file
```
