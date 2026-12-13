# alebani-sync

A single Cloudflare Worker with one KV namespace. It is the whole backend: it
stores one document per learner name and merges whatever a device sends into
whatever it already has.

## Deploy it (about five minutes, all on your Mac)

You need a free Cloudflare account. Everything below runs from this folder.

```sh
cd alebani-sync
npx wrangler login                        # opens a browser, approves this machine
npx wrangler kv namespace create PROGRESS # prints an id
```

Paste that id into `wrangler.jsonc` where it says `PASTE_THE_KV_NAMESPACE_ID_HERE`, then:

```sh
npx wrangler deploy
```

Wrangler prints the live URL — something like
`https://alebani-sync.your-name.workers.dev`. Check it:

```sh
curl https://alebani-sync.your-name.workers.dev/health     # -> {"ok":true}
```

Last step: put that URL into the app. Open `../alebani/sync.js`, set

```js
const BUILT_IN_URL = "https://alebani-sync.your-name.workers.dev";
```

and copy the file over the local one in your German project folder too, so both
copies stay the same. Commit, push, and sync is live.

## How it behaves

| Route | What it does |
|---|---|
| `GET /p/:name` | returns that learner's document, or 404 if the name has never synced |
| `PUT /p/:name` | merges the posted document into the stored one, saves, returns the merged result |
| `GET /health` | `{"ok":true}` |

Merging keeps the **better** of each value rather than the newer one: the higher
star rating and accuracy per unit, the higher right/wrong counts per word, the
longer streak, the union of badges, and the day-by-day XP history. Nothing a
device knows is ever dropped, and the order in which devices sync does not
matter — which is also why KV's eventual consistency is harmless here. A device
that reads a slightly stale copy merges onto it and pushes the union back.

Total XP is the larger of the two running totals and the sum of the merged
history, so XP earned on two devices on *different* days is recovered. Two
devices used on the *same* day keep the larger of that day only.

## What it does not do

There is no password. The learner's name is the only key, by choice — with two
people on four devices, a PIN was more friction than it was worth. In practice
that means anyone who learns the Worker URL and guesses `henry` can read or
overwrite that progress. Two things soften it: the browser side only ever sends
merges, never deletes, and every write keeps the previous document for 30 days:

```sh
npx wrangler kv key get --binding PROGRESS "p:henry:prev" --remote
```

If that ever stops being enough, the smallest fix is a shared secret header
checked by the Worker and stored in the app — say the word and I will add it.

## Costs

The free plan covers this many times over: 100,000 Worker requests and 100,000
KV reads a day, against maybe a few dozen requests a day from two learners.
