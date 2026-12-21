# Cold arrivals

[Cold arrivals](https://derekbreden.com/arrivals/) publishes an index of every
clickable, spoiler-free Cold Arrival confirmed active across Derek’s public
repositories, alongside its live self-hosted static bundle and machine-readable
[`arrivals.json`](https://derekbreden.com/arrivals/arrivals.json) (mirroring
[Design idioms](https://derekbreden.com/idioms/)).

## How a repository registers an active Cold Arrival

Add `.agents/arrivals.json` to any public repository (beside `.agents/craft.json`):

```json
{
  "arrivals": [
    {
      "slug": "my-product-arrival",
      "title": "Product — Channel → Transition → First Screen",
      "channel": "app-store",
      "trigger": "Exact search query or message trigger",
      "device": "phone",
      "root": "bars/ux/arrival",
      "entry": "index.html",
      "summary": "One-sentence description of what the user walks through.",
      "steps": ["Threshold", "Transition", "First Screen"],
      "public_safe": true
    }
  ]
}
```

## Active confirmation & bundling

Run from the repository root (or via `cold-arrival publish [--push]`):

```sh
python3 arrivals/build.py          # discover & confirm from ~/Developer/* checkouts
python3 arrivals/build.py --check  # fail if site/arrivals/ drifted from active repos
python3 arrivals/build.py --github # discover & confirm from public GitHub derekbreden/* repos
```

For every declared entry, `build.py` confirms:

1. `public_safe` is `true` and the source repository is public (never private repos).
2. `root` and `root/entry` exist and are Git-tracked on `HEAD` (`git ls-files`).
3. Every relative `src` and `href` across HTML files inside `root` resolves inside `root` with zero missing files or parent-directory escapes.
4. The entry HTML contains zero evaluation spoilers or rubric banners.
5. Copies the latest Git-tracked static bundle into `site/arrivals/<slug>/`, stamps exact source commit provenance into `site/arrivals/arrivals.json`, enriches catches/previews from `harness/craft/cold-arrival/arrivals/<slug>/` when present, and prunes any `<slug>/` folder no longer active in any repo.

`site/arrivals/` loads nothing from any external host. Commit the generated
output; `door` serves `site/` directly from `main` within a minute.
