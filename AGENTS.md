# derekbreden.com

This repository holds derekbreden.com and door, the server that answers for it and for Derek's other sites.

## The front page

- The machines serve `site/` as it stands on `main`. A push reaches visitors within a minute and
  releases nothing.
- `portfolio/build.py` writes `site/index.html` and `site/thumbs/` from `portfolio/sites.toml`.
  Change the list or the script and run `python3 portfolio/build.py`; its output is not edited by
  hand. `site/style.css`, `site/portfolio.js`, and `site/favicon.svg` are written by hand.
- Original front-page art lives in `portfolio/art/`: run `python3 portfolio/art/studio.py` (with
  Pillow) to draw both rooms, the loop, and the sharing image before rebuilding the gallery;
  `python3 portfolio/art/lincoln.py` (with Pillow) draws Lincoln in daylight and at night;
  `python3 portfolio/art/lettering.py` (with `fonttools[woff]`) builds the Workshop display font.
- Run `python3 portfolio/build.py --refresh` to refresh book covers, product views, and film frames
  from sibling checkouts via `portfolio/photograph.py` (requires ImageMagick and Poppler's `pdftoppm`).
- The page loads nothing from another host: no fonts, scripts or images.

## Derek’s Digest

- [Derek’s standing when spell](https://derekbreden.com/words/#digest) has two readers.
  Spell the moment back to him in his own words, “compressed and cohered”. He welcomes
  a refashion, rearrangement or edit. Tell it so his family can read just that story,
  knowing him but having seen none of the chat. Tell who did what in the
  Derek / Computer tense. Keep direct quotes exact, including a speaker’s “I”.
  When Computer writes in Derek’s voice, check who “I” is in each line.
  Restore the words between quotations and see who the story gives them to.
  Check counts and the order of events against the originals too.
  Recheck the exchange through what he said next. An old reply can be quoted
  accurately and still be wrong. Show what the words asked Computer to do.
  On [page three](https://derekbreden.com/digest/2026-12-26/love/) the typing
  box could stay the same size. Derek still had to be able to write without
  talking. Keep private details out of the public edition. A guess about what
  he felt stays a guess.
- [The latest edition](https://derekbreden.com/digest/) goes first on the front
  page. Each story needs less than one small page of text. Use pictures when they
  help tell it. The print size follows the [regular US Reader’s Digest trim](https://www.trustedmediabrands.com/wp-content/uploads/2025/10/RD_Media_Kit_2026_Final.pdf#page=8).
- Write each edition once in `portfolio/editions/YYYY-MM-DD.toml`. A line is a
  paragraph, `> ` sets off speech, `*words*` adds emphasis, and `[photos]` places
  a strip of pictures from the dated site directory. Review the words, pictures
  and metadata before publishing. Preserve dated paths and story slugs so that
  a story sent to someone stays theirs to read.
- Run `python3 portfolio/print_digest.py` with ReportLab, fontTools[woff] and
  Poppler’s pdftoppm, then `python3 portfolio/build.py`. The first makes the PDF
  and cover and checks the fit. The second builds the web issues, the individual
  stories and the front page from the same source, newest date first. Verify the
  print pages, phone layout and individual story links.

## The grail notebook

- `grail/` draws the notebook at derekbreden.com/grail into `site/grail/`. Its limits, and how to
  draw a page, are in [`grail/AGENTS.md`](grail/AGENTS.md).

## Design idioms

- The [glossary](https://derekbreden.com/idioms/) and its [data](https://derekbreden.com/idioms/glossary.json)
  share one source. See [how to write an entry](idioms/AGENTS.md).

## Cold arrivals

- [Cold arrivals](https://derekbreden.com/arrivals/) and its [index](https://derekbreden.com/arrivals/arrivals.json)
  are built from Git-tracked `.agents/arrivals.json` manifests across public repositories via
  `python3 arrivals/build.py` (or `cold-arrival publish [--push]`). See [arrivals/AGENTS.md](arrivals/AGENTS.md).

## Summarized

- `site/summarized/index.html` is a standalone page served at `derekbreden.com/summarized/` holding Derek's short summaries (written by hand).

## abrleth.com

- `site/abrleth/index.html` is abrleth.com: Derek's four lines exactly as he typed them, with
  justified alignment, and nothing else on the page.
- “When mobile then rotate”. On a touch screen the lines lie a quarter turn off, however the
  screen goes. With the rotation lock on, turning the top of the device to the left brings them
  level. Without the lock the screen follows the hand and the lines turn again: “Then they will
  be stymied as they must be for safety”.
- An agent called this a child-proof cap, “press and turn”, where the lock is the press. He
  answered “Correct.” The page says nothing about it. To someone who hasn't met it, in his
  words, “Nothing happens.”
- After changing the page, hold a phone at 0, 90, 180 and 270 with the lock on and with it off.
  The lines come level in one case only: lock on, top to the left.

## Words

- `site/words/index.html` is derekbreden.com/words: Derek's words and nobody else's, each line exactly as he typed it,
  in the order he said it. Nothing of ours goes on it: no heading, date or note. Its script lights his marks and leaves
  the text alone.
- Every word he teaches goes on it the same night, without his asking. He was asked just that on 2026-12-26 and said
  “Yes.” Put the line that taught it in its place, copied from his own message
  (`jsonl2md search '...' --literal --human-only`). Any other line needs to be one he has said in public or asked to
  have there.
- His private apps' names, private chats, notes and recordings stay off it. Where the line that taught a word has some
  of that, use an unbroken piece of the line that doesn't. If there is no such piece, leave the word off and tell him.
- The words at the top are “things we do around words”: do-words he typed, in the order the first line of each comes.
  `/words/#help` shows only the lines that do that, with or without scripts. `data-do` on a section names what its lines
  do, as many as fit. A new do-word needs a line of his, a link at the top, its place in the style sheet's filter list
  and its stems in the script's `said` list.

## For somebody else’s agent

- Derek wants to be able to tell his family, “point your agent at derekbreden.com and it could
  probably answer any question you like about me.” [`site/llms.txt`](site/llms.txt) is where that
  agent starts. It says who he is, what each page holds and how to search what he has typed.
- [derekbreden.zip](https://derekbreden.com/derekbreden.zip) is the same site in one dated file, with
  every page and conversation as plain text that a search through a folder can read.
  `transcripts/publish.sh` runs `zip/build.py` every four hours. When anything is new it goes to R2,
  and `door-zip` answers for it on every machine. The button on the front page asks
  `/derekbreden.zip.json` for its date and size.
- Only what the site already serves goes in the zip. It comes from `main` on GitHub and from the
  public transcripts database, and nothing else on this Mac.
- When you add a page or change one of the facts “In short”, change `site/llms.txt` in the same
  commit. The page joins the zip by itself under its own description. Give it a line in
  `zip/START-HERE.txt` if it answers something people ask.
- Check a change to either with a fresh agent that has only the address, or only the folder, and the
  questions a niece would ask. Run `python3 -m unittest discover -s zip` after changing a script there.

## Transcripts

- [Transcripts](https://derekbreden.com/transcripts/) lets readers search Derek’s conversations
  with AI since August 2024. Four charts draw on the same archive. Include his personal and
  project chats, the conversations behind his [biography](https://derekbreden.com/biography/)
  and the exchanges between agents. Derek said “That includes ALL of ~/Developer” and
  “all transcripts regardless of starting project”. The starting folder, including a private
  project, a nested folder or no recorded folder, can affect the label only. Check coverage
  by conversation ID. Several projects appear together under “personal”.
- Publish the dialogue with sensitive details removed. Leave out conversations Derek has kept
  private, raw tool calls and results, automatic memory imports and the contents of attachments,
  including text read from pictures. Publishing a conversation leaves repository visibility alone.
- `transcripts/build.py` builds the scrubbed, read-only SQLite FTS5 archive from `~/.local/share/transcript-index/index.db`, writes `site/transcripts/stats.json`, compresses it with `zstd`, and uploads `transcripts/latest.db.zst` + `transcripts/manifest.json` to the `door-records` Cloudflare R2 bucket (`--upload` via `lockbox run -e door-r2 -e anthropic --`). `transcripts/publish.sh` does that every four hours when something is new.
- Keep the opt-in and redactions at `~/.config/transcript-publish/personal.json` on the publishing
  Mac. Pass that path to `--personal` when building the full archive. The normal four-hour job
  does this. The file lists private terms, excluded sessions and passages by their original
  turn numbers. Never commit this file. Check the final searchable text, including titles and
  replies copied into other rooms. The same database feeds the ZIP.
- `transcripts/knew.py` finds the times Derek or an AI "pretends to have known", in his definition. Two Haiku readers flag moments in each main chat once it has been quiet for two hours, and Opus has to say yes to a moment twice. Take a wrong one off the page by adding it to `WRONG`.
- `~/.config/transcript-publish/knew.sqlite3` holds every answer those models gave, so nothing is paid for twice. Without it the next runs read the whole archive again, for about $20.
- `door-transcripts` mirrors that compressed archive from R2 on every `door` machine and answers `/transcripts/api/stats`, `/transcripts/api/search`, `/transcripts/api/session`, server-rendered pages under `/transcripts/s/...`, `/transcripts/archive/`, `/transcripts/repo/...`, and the dynamic `/transcripts/sitemap.xml` (referenced from `site/sitemap.xml` and `site/robots.txt`). Static UI lives in `site/transcripts/`; `press-python portfolio/art/heads.py` draws its heads and tool sprites.
- Run `python3 -m unittest discover -s transcripts` after changing either script.

## door

One Rust program that answers for Derek's sites, records every connection and request in full
except for the visitor's address, and serves a private analysis site over those records. It runs on small Linux machines that
visitors connect to directly; nothing else sits in front of it. Everything below is about `door/`,
and its paths start there.

### Layout

| Crate | What it holds |
| --- | --- |
| `door-record` | The record written for every connection and request, the cut that keeps a full address out of it, and the format of what a page's recorder posts. The shared vocabulary. |
| `door-address` | What needs a client's full address while its connection is open: the daily visitor stand-in and crawler address lists. |
| `door-wire` | Parsers for what arrives on the wire: TLS ClientHello (with JA3 and JA4), the first TCP packet, the HTTP/2 preface. No I/O. |
| `door-net` | Accepting connections: reading the first TCP packet and kernel counters on Linux, reading the ClientHello before TLS starts. |
| `door-sites` | Serving a static site from a directory the way GitHub Pages does, and keeping that directory in step with a GitHub repository. |
| `door-store` | The object store (Cloudflare R2, a local directory, or memory). |
| `door-spool` | Writing records to disk and shipping them to the object store in batches. |
| `door-analysis` | Building the SQLite analysis database from record files: classification, location, visits, and deciding from a connection's shape and a page's recording who is a person. |
| `door-ui` | The private analysis site: pages and JSON over the analysis database. |
| `door-auth` | Passkey sign-in and sessions for the analysis site. |
| `door-acme` | Certificates: storage, selection by server name, issuing and renewing with ACME. |
| `door-update` | A machine replacing its own binary with the latest release. |
| `door-transcripts` | Syncing the scrubbed public transcripts SQLite FTS5 archive from object storage and answering `/transcripts/api/...`, SSR session/archive pages, and `/transcripts/sitemap.xml`. |
| `door-zip` | Keeping the newest zip of a site from object storage on every machine, and answering for it and for its date and size. |
| `door` | The binary: configuration, wiring, the HTTP server loop, the recorder script every hosted page loads, and the same-origin Join broadcast relay (`/-/joins`, `/-/joins/stream`, `/-/joins.js`). |

`crates/door-analysis/schema.sql` is the contract between `door-analysis` (writes) and `door-ui`
(reads). Add columns freely; never rename or repurpose one.

### Working here

- Rust is at `/opt/homebrew/opt/rustup/bin` and is not on `PATH`:
  `export PATH=/opt/homebrew/opt/rustup/bin:$PATH`. Run cargo from `door/`.
- Build and test one crate at a time: `cargo test -p <crate>`, `cargo clippy -p <crate>`.
  This Mac has 8 GB of memory, so never start a second cargo command while one is running and
  never use `cargo build --release` locally.
- Many dependencies here are newer than a model's memory of them. Read the version actually
  in use before calling it: sources are under `~/.cargo/registry/src/` after `cargo fetch`.
- Never print a secret. Keys come from the environment; print lengths or booleans only.

### A client's full address

A client's full IP address is known only while that client is connected. Nothing keeps it
afterwards: not a record, the analysis database, the object store, the machine's log, a file,
or a table in memory. `door/README.md` says what is kept instead and why.

- The full address exists in `door`'s `ConnCtx::peer` while a connection is open. Nowhere else.
- Anything new that would write or remember an address (a log line, a column, a header copied
  into a record, an error message, a rate limit, a cache key) uses
  `door_record::net_of(address)` instead, or nothing.

### The page recorder

The page reports what happened and the server decides what it means.

- `crates/door/src/hand.js` sends raw pointer, touch, wheel and scroll events. It never sums,
  scores or decides anything, never reads what is typed, and stores nothing in the browser.
- What counts as a hand is `door_analysis::hand::clears_bar`. A change to it, or to
  `door_analysis::shape`, needs `DB_VERSION` raised in `crates/door-analysis/src/ingest.rs`, so
  that every past recording is judged by the new rule.
- A change to what the script sends is also a change to `door_record::hand`, which describes
  the format, and to the wording of `crates/door/src/privacy.rs`, which tells visitors.

### Code

- `#![forbid(unsafe_code)]` in every crate except `door-net`, where each `unsafe` block carries
  a `// SAFETY:` line.
- Nothing a remote client can send may panic the server. No `unwrap`, `expect`, indexing or
  unchecked arithmetic on data that came off the wire.
- Comments say why, not what. Documentation describes the code as it is.
- Errors: `thiserror` types in library crates, `anyhow` only in the binary.
- Tests sit beside the code they test and run without network access.
