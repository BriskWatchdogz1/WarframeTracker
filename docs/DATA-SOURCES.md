# Data sources

Everything here was verified by fetching the source and inspecting the result,
not taken from documentation. Numbers are from 2026-08-23.

---

## 1. Public Export — the official manifests

**Index:** `https://origin.warframe.com/PublicExport/index_en.txt.lzma`
(HTTP 200, 490 bytes, 16 entries)

**Manifests:** `https://content.warframe.com/PublicExport/Manifest/{filename}!{hash}`

Two traps, both of which cost the previous attempt time:

1. The index is **LZMA_ALONE** framed, not `.xz`. Python needs an explicit
   `lzma.LZMADecompressor(format=lzma.FORMAT_ALONE)`.
2. Its lines end in **CRLF**. An untrimmed `\r` lands in the manifest URL and in
   the stored hash, so that every stored value ends in `\r`. An earlier attempt
   had exactly that.

Each line reads `filename!hash`. The hash changes whenever the data changes, so
comparing it against the stored one is what makes an update cheap: when nothing
changed, an update costs a single 490-byte fetch. The manifests fetched are
those listed in `sources.manifests`; a full download of the six in the table
below takes about 3.3 seconds.

The tool runs this update by itself, at most once in 24 hours and only
when reference data is already there; the first download stays the Setup page's
button, and `[update] auto_fetch = false` turns the automatic run off. One run is the index request,
the manifests that changed, a rebuild (0.5 s on a full reference database) and one request
for the drop-table page (section 3), so vault status, which rotates by itself,
no longer waits for the button. Each run is a `fetch_log` row of job `reference`;
a failed run is not repeated for 24 hours, and a `wf update` from a shell counts
as a run for the schedule.

### What we use

| Manifest | Size | Contains |
|---|---|---|
| `ExportWarframes_en.json` | 226 KB | Warframes, 125 entries |
| `ExportWeapons_en.json` | 595 KB | Weapons, 837 entries |
| `ExportResources_en.json` | 979 KB | Components and resources, 3522 entries — **and the ducat values** |
| `ExportRecipes_en.json` | 1263 KB | Recipes, 1866 entries — the only place set composition exists |
| `ExportRelicArcane_en.json` | 3169 KB | Relics, 3261 entries, 3089 with drop tables |
| `ExportSentinels_en.json` | 11 KB | Sentinels |

`ExportCustoms`, `ExportGear`, `ExportUpgrades`, `ExportKeys` and
`ExportFusionBundles` are read only so that their names can be recognised and
dismissed; `ExportManifest.json` gives the icon paths.

### Mods and arcanes

The build also fills the table `upgrades` (`wft/upgrades/catalogue.py`).
Mods are the entries of `ExportUpgrades`, with `fusionLimit` as the maximum
rank, and the Railjack mods of the list `ExportAvionics` in the same file, filed
under the type `RAILJACK`. Arcanes are the entries of `ExportRelicArcane` without `relicRewards`;
their maximum rank is the number of `levelStats` steps minus one.

The export marks special cases only by path and codex flag: `/Mods/Immortal/`
(Requiem), `/Mods/Randomized/` (rivens), `/Mods/Antiques/` (operator mods),
`/PvPMods/` (Conclave), `/Beginner/` (flawed), `excludeFromCodex` and arcanes
without rank steps (hidden).

One case takes all entries to tell: a mod under `/Intermediate/` or `/Expert/`
that has the name of a mod outside both folders is a `variant` of it, which the
market list does not carry. A mod under `/Expert/` with a name of its own (the
Primed mods) stays an ordinary one.

Two further sources add what the export lacks, told apart by the column
`origin`:

- `market`: an entry of the market's item list with a `gameRef` the catalogue
  does not know, a whole `maxRank`, and the tag `mod` (without `riven` and
  `locator`) or `arcane_enhancement`. It is written when the item list is
  stored, and a data update leaves it in place unless the export now has it.
- `curated`: `wft/data/curated/upgrades.toml`, added by hand and currently
  empty. Once one of the other two brings an ordinary thing of the same name and
  kind, whatever its upper and lower case, the curated row goes, and holdings
  and journal move to the real `uniqueName`.

Measured on 2026-12-28, the market's list has 10 mods and 5 arcanes that the
export lacks, among them Maglev, Quick Thinking and the Zid-An arcanes.

Under one `uniqueName` the export wins over the market list, and that over the
curated file.

A database that had its game data before this table existed is filled from the
manifests on disk when the tracker or `wf` starts, without a request.

Names are not unique: many mods exist under one name with different maximum
ranks or paths. Everything is keyed by `uniqueName`, and `display_name` adds a
suffix where a name alone would not say which one is meant. In the manifests of
2026-12-28 there are 181 arcanes of the export that are no special case (the
market list adds 5), while the game counts 179; no field of the export was
found that tells which entries the game leaves out.

### The file of holdings and prices

`wft/upgrades/transfer.py` reads and writes one JSON format. `wf upgrades
import FILE` reads it (`--dry-run` only says what would happen), `wf upgrades
write-prices FILE` writes the prices of the database in it, `wf upgrades
write-holdings FILE` the mods and arcanes held, and `wf upgrades status` shows
what is there. Both sections may be left out.

```json
{"format": "warframe-tracker-upgrades", "version": 1,
 "holdings": {"mod": {"complete": true, "read_at": "2026-01-02T12:00:00Z",
                      "rows": [{"unique_name": "/Lotus/...", "rank": 10, "count": 1},
                               {"unique_name": "/Lotus/...", "rank": null, "count": 1}]},
              "arcane": {"complete": false, "rows": []}},
 "prices": {"written_at": "2026-01-02T15:00:00Z",
            "rows": [{"unique_name": "/Lotus/...", "slug": "vitality", "name": "Vitality",
                      "kind": "mod", "max_rank": 10,
                      "rank0_min": 4, "rank0_count": 12, "max_min": 38, "max_count": 5,
                      "fetched_at": "2026-01-02T15:00:00Z"}]}}
```

- Times are UTC. `rank` is null for a copy whose rank could not be told.
- A `complete` section holds all there is of its kind: everything else of that
  kind goes to 0. An incomplete one only writes the rows it names, and a count
  of 0 in it is passed over. Each kind is one import and can be undone.
- A price is stored where there is none or an older one. A time in the future
  counts as now. `name` is needed for a thing the game data does not have; such
  a thing is added as one only the market knows.
- A file with a row that cannot be taken writes nothing. Names nobody knows can
  be left out with `--skip-unknown`.

`write-prices` cuts `fetched_at` to the day (`00:00:00Z`).

`write-holdings` writes the `holdings` section alone, so that another program
can read what is held, and `wf upgrades import` takes the file back.

- Each kind, `mod` and `arcane`, is there with `"complete": true`, also with no
  rows: what the file does not name is not held.
- A row is one thing at one rank: `unique_name`, `name`, `rank`, `count` and
  `max_rank` (the highest rank the thing has). `name` and `max_rank` are for the
  reader, an import passes over them. Rows are sorted by `unique_name`, then
  rank, an unknown one (`null`) first.
- `read_at` is the time of the newest import of that kind that still stands, and
  left out where there is none. A count corrected by hand does not move it.
- `written_at`, beside `holdings`, is when the file was written.
- A thing only the market or the curated file knows is an unknown name to an
  installation that does not have it (`--skip-unknown`).

### The file of parts, built items and relics

`wf inventory --write FILE` writes what is held of them. Nothing reads
this file back; a backup is what restores.

```json
{"format": "warframe-tracker-inventory", "version": 1,
 "written_at": "2026-01-02T15:00:00Z",
 "parts": [{"unique_name": "/Lotus/...", "name": "Rhino Prime Blueprint",
            "item": "/Lotus/...", "needed": 1, "blueprint": true, "count": 2,
            "source": "manual", "updated_at": "2026-01-02T12:00:00Z"}],
 "items": [{"unique_name": "/Lotus/...", "name": "Rhino Prime",
            "category": "warframe", "prime": true, "count": 0,
            "mastered": true, "source": "profile", "updated_at": null}],
 "relics": [{"unique_name": "/Lotus/...", "name": "Axi H3 Relic [Radiant]", "count": 3,
             "source": "video", "updated_at": "2026-01-02T12:00:00Z"}]}
```

- `parts` and `relics` hold what has a count above 0. `items` also holds what is
  mastered and no longer held, with a count of 0.
- Each refinement of a relic is a row of its own; all but Intact name it in
  brackets.
- `name` is English, and null where the game data does not have the thing.
- A row of `items` says what it is: `category` as the tracker files it (such as
  `warframe`, `primary` or `melee`) and `prime`.
- A row of `parts` says what it belongs to: `item` is the `unique_name` of that
  item (null where there is none), `needed` how many of the part the item takes,
  and `blueprint` whether the part is a blueprint.
- `category`, `prime`, `item`, `needed` and `blueprint` are null where the game
  data does not have the thing.
- Times are UTC. `updated_at` is null where the row carries none, as for an item
  known only as mastered.
- Rows are sorted by `unique_name`.

A release brings prices in `wft/data/upgrade_prices.json`, written with
`write-prices` before it is built. A start of the tracker or of `wf` takes them
in once for each such file.

### A game that is not in English

The export exists per language (`index_de.txt.lzma`, `…_de.json`; likewise
`fr`, `es`, `it`, `pt`, `pl`, `tr`). While the
game is set to another language than English, the same update also fetches the
manifests that name things (`sources.local_manifests`), and the build stores
those names in the table `local_names`. Fetched once for each of the
eight languages the tracker reads: 11 files, 3,408 names each. A blueprint has no name there:
the reward screen shows the name of what it builds plus the language's word for
blueprint (`wft/data/localnames.py`, `compose`). Soft hyphens occur in the
names and are removed. For the inventory import the build also stores every
other name of those manifests, and its blueprint, in `local_decoys`: the
untracked things a tile can show, recognised so that they are dismissed
(`ignored_names` for English). A tile whose name reads in full as one of them
is dropped from the review too, where the first reading had lost the first line
of the name. The pages show those names through one object,
`db.GameNames`, loaded once per page; it also turns a name typed in the game's
language back into the English one before anything is looked up or written.
Relics are not in that table: their name is put together from the shape and the
refinement words in `wft/gamelang.py`, where each language also says how it
writes a blueprint ("Plano de {item}", "{item} (Schéma)") and whether names are
compared without their accents. The database, the logs, the command line and everything
sent to the market stay English.

### Structure notes

**Every relic has exactly 6 rewards.** Verified: 3088 of 3089 have six, a single
one has eight. This is the basis of the search-space reduction.

```json
{
  "name": "Axi H3 Relic",
  "uniqueName": "/Lotus/Types/Game/Projections/T4VoidProjectionZephyrPrimeCSilver",
  "relicRewards": [
    {"rewardName": "/Lotus/StoreItems/Types/Recipes/WarframeRecipes/HydroidPrimeSystemsBlueprint",
     "rarity": "RARE", "tier": 0, "itemCount": 1}
  ]
}
```

**Rarity is right there in the data.** An earlier attempt ignored it and hardcoded
`rarity: 'Common'` on every reward.

**Reward names are store items.** `/Lotus/StoreItems/Types/Recipes/…` and
`/Lotus/Types/Recipes/…` are the same object seen from two sides of the game's
economy. Strip the `StoreItems/` segment to join.

**Ducats live in `primeSellingPrice`** on `ExportResources` entries. 406
components carry it; values are 15, 25, 45, 65 or 100. Blueprints carry their
value on `ExportRecipes`; the loader reads both.

---

## 2. Naming is inconsistent, and this is the hard part

The export describes a build system, not a catalogue. Three separate obstacles
sit between a `uniqueName` and a name a player would recognise:

**a) Warframes hide behind codenames.**
`/Lotus/Powersuits/Cowgirl/` is Mesa, `Alchemist` is Lavos, `AntiMatter` is
Nova, `YinYang` is Equinox. These paths carry **no `name` field at all**, and no
manifest maps the codename back. This is why `curated/warframe-codenames.json`
cannot be derived and must be maintained.

**b) Weapons often have no entry for their result type.**
Dual Zoren Prime builds into
`/Lotus/Weapons/Tenno/Melee/Axe/PrimeZoren/PrimeZorenAxeWeapon`, which appears
in no name index. The readable name has to come from the blueprint
(`DualZorenPrimeBlueprint`) or from the shared prefix of the component names
("Dual Zoren Prime Blade" + "Dual Zoren Prime Handle").

Getting this wrong is expensive: an early version of the loader discarded any
recipe whose result had no name, losing 520 reward targets and two thirds of
the ducat values.

**c) Relics drop component *blueprints*, not always components.**
`SarynPrimeSystemsBlueprint` builds `SarynPrimeSystemsComponent` — two unique
names for what a player calls one thing. Warframes work this way; weapons drop
the piece itself (`DualZorenPrimeBlade`). Both must be matchable by OCR, so both
are stored, with the blueprint marked `alias_of` the component. **Anything that
counts set progress must filter on `alias_of IS NULL`**, or a four-piece
Warframe set reports seven pieces.

Resolution order used by the loader, after these findings: direct name lookup →
codename table → blueprint name minus " Blueprint" → shared prefix of component
names. Result: 20 unresolved reward targets out of 595 distinct ones, and those
20 are legitimately not set pieces (Forma, Kuva, Ayatan sculptures) except the
Akbronco Prime pair.

---

## 3. Vaulted status — not in the official data

The Public Export does not say whether a relic still drops.

**Source used (since 2026-09-25):** DE's official drop tables,
`sources.droptables_url`
(`warframe-web-assets.nyc3.cdn.digitaloceanspaces.com/…/hnfvc0o3jnfvc873njb03enrf56.html`,
the link in the Update 44 patch notes; HTTP 200, 4.48 MB on 2026-09-25).

- One HTML page: every mission, key, dynamic-location, sortie, bounty and
  enemy reward table, then the contents of every relic (`<h3 id="relicRewards">`).
- A relic named in any reward table is available; every other relic is
  vaulted. The contents section never counts.
- Joined on the relic name, exact and case folded (the page writes "Requiem
  Iii"); all 799 names in the database have a contents table on the page
  (2026-09-25).
- Kept as `droptables.html` in the data directory for other local tools;
  `wf droptables` refreshes it and the vault status alone. The page is fetched
  with every reference data update, which also runs by itself once a
  day (section 1).
- A page that does not look like this is refused and nothing is written —
  see `wft/data/vaulted.py`.

**Replaced: WFCD `Relics.json`**
(`raw.githubusercontent.com/WFCD/warframe-items/master/data/json/Relics.json`,
8.65 MB). Its `"vaulted"` looked like a stated fact and joins on `uniqueName`,
which is why it was chosen first. It is derived: WFCD's relic
generator sets `vaulted: drops.length === 0` from drop locations read off the
previous `warframe-items` build, so it trails DE by at least one build. Two
days after Update 44 it had all five new Citrine relics vaulted and fifteen
rotated-out relics available, although the same file's `drops` field already
matched DE's page.

**Rejected: `https://drops.warframestat.us/data/relics.json`** (HTTP 200,
2.39 MB). It lists all 771 relics, active and vaulted alike, **with no flag
distinguishing them** — identical in that respect to the official manifest. It
was in an early draft of our config and would have silently produced a vaulted
status of "unknown" for everything.

**Note:** `api.warframestat.us` has no relic endpoint — `/relics` and
`/pc/relics` both return 404.

### Vaulted at the part level

Vaulted is a property of the **relic**, not of the part. A part usually drops
from several relics, some vaulted and some not — the wiki page for Dual Zoren
Prime shows its Handle coming from Axi A22 (available) and Axi P8 (vaulted)
alike.

- For the reward screen: use the relic actually opened. No aggregation needed,
  and no ambiguity.
- For a general "is this hard to get" display: compute
  `vaulted_relics / relics_containing_part`. 1.0 means vaulted, 0.0 means
  farmable, anything between means restricted availability.

---

## 4. Curated data

See `wft/data/curated/README.md`. Short version: the manifests cannot express
Warframe codenames or Equinox's nested nine-part structure, so those files are
required rather than convenient. The duplicate-component and item-dependency
files were *confirmed derivable* from recipes and are kept as cross-checks —
a disagreement between the two is reported, since it usually means the game
changed.

---

## 5. warframe.market — what a set is worth in platinum

**Base:** `https://api.warframe.market/v2/` (API version 0.25.0, checked
2026-08-28)

| Endpoint | What it gives | How often |
| --- | --- | --- |
| `/items` | 3840 tradable things: slug, id, tags, ducats, `gameRef` | stored; again on a lookup that meets a part missing from it, at most once a click or key press and only when the list is older than `sources.market_catalogue_max_age_hours` (24) |
| `/orders/item/{slug}/top` | up to five sell and five buy orders of online users | per part or set, stored; again when the price is no longer current (7 days), or on **Refresh all prices** |
| `https://api.warframe.market/v1/items/{slug}/statistics` | closed trades by day | reward screen only, per part, stored; again after 7 days |

**The sales figures** come from the older API (`v1`), which counts as deprecated;
no date for its end is known. The slug is the same as in `v2`. Read from the
answer: `payload.statistics_closed["90days"]`, one row per day, with `datetime`
and `volume`. The sum of `volume` over the 30 calendar days before today (UTC)
is stored; a day without a row counts as 0, and so does a listing without any
row, so a part nobody bought for weeks does not keep the figure of its last
busy month. Where the newest row is today's or later, the clock of the computer
is behind, and the days are counted back from that row. It is asked after every price of a reward screen, for a
part whose line shows a number. The line says `often sold` from
`sources.market_often_sold_per_day` sales a day (37) and `rarely sold` below
`sources.market_rarely_sold_per_day` (9); `sources.market_trade_counts` switches
it off. It does not count in the recommendation.

An address that is gone, another 4xx or an answer that cannot be read stops
these requests for `sources.market_pause_hours`
(`market_statistics_failed_at` in `meta`); no price is lost by it. A refusal
pauses everything, as for a price. No answer at all, or a 5xx, ends the lookup
and is not remembered.

No request sends a `Platform` or `Crossplay` header. The API documentation names PC
and crossplay off as the defaults, so the orders should be those (not compared with
an answer to a request that has the headers).

**When a request is sent.** Never by opening a page. There are two triggers:

* the buttons **Look up platinum prices** and **Refresh all prices** on the pages
  Ducats, I want and I offer, for the rows of that list;
* the hotkey on a reward screen (and **Trigger test capture**, which does the same),
  for the up to four rewards shown, prices and sales figures. It can be switched off:
  `sources.market_reward_prices`, or the box under Settings, Rewards.

**The join is exact.** Every item carries `gameRef`, which is the `/Lotus/...`
identifier this database already uses as its primary key —
`orthos_prime_set` → `/Lotus/Weapons/Tenno/Melee/Polearms/PrimePolearmWeapon`.
No name matching, the same as the vault status. 1108 of the 3840 are things
this tool tracks.

**The list grows with the game.** A Prime that comes out after the list was
stored has no slug until the list is fetched again, which is why a lookup that
meets such a part asks for the list too, a button before the prices and the
reward screen after them. A part still missing from a recent list is not
traded on warframe.market (Forma, quest blueprints), and the pages say so
instead of offering a lookup. A list of which nothing matches the
game data is an error and is not stored.

**Their rules** (docs.warframe.market/docs/rules/overview) are followed
deliberately, not by accident:

* a named `User-Agent` with a version — they ask for it so unfamiliar traffic
  can be placed rather than blocked, and explicitly forbid browser strings;
* no mirroring of their site — this shows a price beside a set a player owns
  and offers no browsing, search or order placement;
* requests for parts and sets only for what is on screen, only after a click or
  the hotkey, and each price kept for 7 days; mods and arcanes by the rotation
  below, slowly and with a visible switch;
* nothing that places, edits or answers an order.

**The rotation through mods and arcanes**. Their prices are the one
thing asked for without a press. While the tracker is open,
`ui/workers/price_rotation.py` sends at most one request a tick to
`/orders/item/{slug}`: one answer holds both prices, unranked and at maximum
rank, of sellers who are in the game. What is held comes first, in each group
the oldest price first, and a thing whose price is younger than the hold time is
not asked for at all, so with every price current nothing is sent. The item list
is fetched by the rotation only when none of it is stored or something held is
missing from a list older than `market_catalogue_max_age_hours`, at most once
in that time. Nothing is asked while it is switched off, during the pause after
a refusal, while a price button of a page is running, in `wf-gui --self-test`,
or for 15 minutes after a request that got no answer. Two programs on one
database take turns (`market_rotation_asked_at` in `meta`). For the rotation,
`market_pause_hours` and `market_catalogue_max_age_hours` count as at least 1.
One press of a page's price button asks at most 100. Settings, Game data shows
the switch, the pace, the hold time and where it stands.

| Key in `[sources]` | Default | What it sets |
| --- | --- | --- |
| `market_rotation` | true | whether the rotation runs |
| `market_rotation_per_minute` | 1 | requests a minute at most; a higher number than 10 counts as 10, and 10 is fixed in the code |
| `market_rotation_hold_days` | 7 | days a price is kept before it is asked for again, 3 to 21 |

Their rules, as read on 2026-12-28
(docs.warframe.market/docs/rules/overview and warframe.market/tos, section 11),
ask for thrift: "Use caching, reuse responses, avoid tight polling loops" and
"Do not repeatedly fetch large collections or high-traffic endpoints when local
caching would work"; at most 3 requests a second and a user agent of its own.
They may restrict applications that are "primarily website clones, data
mirrors, or traffic offloading layers", and data of the API may, apart from
one's own use, only serve "additional features not available on the Site". The
market can block the tracker without notice; then nobody gets prices from it
any more.

**Rate limit: three requests a second published, two used,** by all threads of
the program together. Staying below the limit is deliberate: probing a
rate limit on a Warframe service has led to an account being locked out of the
game.

**After a refusal nothing is repeated.** The answers 401, 403, 409, 429 and 509
end the running lookup. For `sources.market_pause_hours` the reward screen then asks
nothing and **Refresh all prices** is off; **Look up platinum prices** stays
available, because pressing it is a decision. The time is kept in `meta`
(`market_refused_at`), so a restart does not end the pause. Any other 4xx is
about one listing: the reward screen leaves that listing alone for the same time,
or until the program is closed. When it could not fetch the item list, it does not
try the list again for as long either (`market_catalogue_failed_at`).

**What is stored** (`market_prices`, one row per slug): `sell_min` is what the
cheapest seller asks, `buy_max` is what somebody already offers. The Ducats page
shows both, because a sale lands between them; the Trading pages show `sell_min`.
`sell_median` is the median of the sell orders in the same answer, a half rounded
up, and is what the reward screen shows, so that one seller far below the rest does
not set the number. `sell_median_at` is the time of the answer the median came
from: release 1.5.2 and older renew a price without it, so a row whose
`sell_median_at` differs from `fetched_at` does not count as current (unless
nobody was selling). `sold_30d` is the sales figure and `sold_at` its own time:
older releases renew a price and leave both as they are.

| Key in `[sources]` | Default | What it sets |
| --- | --- | --- |
| `market_price_max_age_hours` | 168 (7 days) | how long a price is current, on every page and the reward screen |
| `market_refresh_min_age_hours` | 1 | how old a price has to be before **Refresh all prices** asks again; at most the value above |
| `market_catalogue_max_age_hours` | 24 | how old the item list may be before it is asked for again |
| `market_reward_prices` | true | whether the hotkey looks up prices |
| `market_trade_counts` | true | whether it also asks how often each part was sold |
| `market_often_sold_per_day` | 37 | sales a day from which a part is often sold |
| `market_rarely_sold_per_day` | 9 | sales a day below which it is rarely sold |
| `market_reward_timeout_seconds` | 5 | timeout of a request of that lookup, for connecting and for each read; the buttons use 20 |
| `market_pause_hours` | 6 | the pause after a refusal |

---

## 6. weeklyRivensPC.json — what rivens actually trade for

**URL:** `https://www-static.warframe.com/repos/weeklyRivensPC.json`
(config key `sources.riven_prices_url`; checked 2026-09-01, Last-Modified
that Monday 00:00:03 UTC — the cadence promised in DE's 2019 announcement
still holds)

| Property | Value |
| --- | --- |
| Publisher | Digital Extremes (forums.warframe.com topic 1077490) |
| Cadence | rewritten every Monday 00:00 UTC with the prior week's trades |
| Contents | ~800 rows: itemType, compatibility, rerolled, avg, stddev, min, max, pop, median |
| Format | JavaScript object literals, **not** strict JSON — unquoted keys, single quotes |
| Auth / limits | none; edge caches a day (`max-age=86400`) |

**This is trade data, not listings.** DE aggregates the platinum actually
paid in riven trades, per weapon and per rolled/unrolled, and excludes
1-platinum friend trades. It is the only source that sees real sales;
warframe.market sees asks.

**Only the current week exists.** Monday's write replaces the file, so
`riven_prices` stores every week the tool sees and history grows locally —
a week never fetched is a hole nothing can refill. One fetch attempt per
program run; the data cannot reward more.

**The numbers are thin.** In a normal week 65 % of weapon rows carry
`pop ≤ 2` — one or two trades. The page pools `pop` across all stored weeks
to tell a thin-but-real market from a rumour, and dims rows where even the
pooled count stays at two or below. `compatibility: null` rows are the
per-category averages for unopened (veiled) rivens.

---

## 7. Fissure board — warframestat.us and the official fallback

**Primary:** `api.warframestat.us` (config `sources.fissures_url`), the
only reachable parsed fissure feed. Its poller sometimes falls behind for hours
while the API itself still answers 200 with valid JSON — seen 2026-08-30 with a
lag of about 3.5 hours, serving an expired board.

**Diagnosis:** compare the newest `expiry` in the payload, and the bundle
`timestamp` from `https://api.warframestat.us/pc`, against the response `Date`
header. The same stale payload under a browser user agent rules out a ban.

**Fallback:** the game's own world state,
`https://api.warframe.com/cdn/worldState.php` (config
`sources.worldstate_url`), refreshed constantly. It replaced the 404ing
`content.warframe.com/dynamic/worldState.php`. Raw format: eras `VoidT1..T6`
(Lith, Meso, Neo, Axi, Requiem, Omnia), missions `MT_*`, nodes `SolNode*`; node
names come from WFCD's `solNodes.json` (config `sources.solnodes_url`).
`fissures.active()` falls back to it when the primary cannot produce a live
board (`_stand_in`, `_parse_worldstate`): when it fails, when every fissure on
it has ended, and when it still lists a fissure that ended longer ago than
`sources.fissures_stale_after_minutes` (default 10). The last case is a poller
that stopped while some of its fissures still run: on 2026-10-14 such a board
showed 11 fissures where the game had 36 open. The official board is the one
shown then, and `FissureView` retries an errored
or empty board on its own every `RETRY_SECONDS`.

## 8. EE.log — the relics of a reward screen

The game writes `EE.log` (path: config `paths.ee_log`, found by `wft/gamelog.py`)
while it runs; the tool only reads it, from the end (`wft/relic/eelog.py`). Time
stamps are seconds since the game started. Measured in one session of the
player's own log (7 MB, 6 reward screens with known outcome) and in 3 further screens; only with the game language English (`-language:en`), other
languages not tried.

The dialog sentences of section 8 are the only lines of it that depend on the
game's language. They are kept per language in `wft/gamelang.py`
(`equip_sentence`, `refine_sentence`, with `{relic}` where the relic stands);
only English has them: they are in no text table of the game and only a log
of a game in that language can show them. In the seven other languages the
loader line names the own relic.

- **Relics of the screen** (`read`): `ResourceLoader ... (/Lotus/Types/
  Game/Projections/T?VoidProjection<Name><Refinement>)`, logged as each player
  loads into the mission, 58 to 248 s before the screen in the 10 screens
  measured and spread over up to 158 s. The relics of a screen are the lines
  after the previous screen's last marker, the 4 newest kept. These are
  everyone's relics; they do not say whose is whose.
- **The player's own relic** (`own_relic`): the last `Dialog::CreateOkCancel(
  description=Are you sure you want to equip <Tier> <Code> Relic for this
  mission? ...` between the previous screen's markers and this screen's. It
  names only the relic taken in, by the printed name of the `relics` table
  ("Meso D8 Relic"); it is logged again in each round of an endless run. The
  search runs backwards in growing blocks up to 30 MB. Without a dialog in that
  stretch the local loader line below names the relic by its identifier. One measured screen had no dialog in a log begun
  about 5 hours before.
- **Refinement of it**: `Resource load completed (/Temp/LocalPlayer...)`, then
  `<player> loadout loader finished.`, then the next `ResourceLoader` line of a
  `Projections/T?VoidProjection...<Bronze|Silver|Gold|Platinum>` within 1 s. Other
  players load as `/Temp/OtherPlayerN_...`. Not logged in the later rounds of an
  endless run; there the refinement comes from the screen's relic lines when
  exactly one carries the name, else it is unknown. In the 7 screens with both,
  this line and the dialog named the same relic.
- **Start of a screen**: `VoidProjections: OpenVoidProjectionRewardScreen...` and
  `VoidProjections: <id> gets reward ...`; markers 30 s or less apart are one
  screen. A screen after a host migration has only the first kind.

Player names and ids appear in these lines and are matched, never stored or
logged. Fixtures: `tests/fixtures/eelog/` (anonymised).

---

## 9. Account profile — what has ever been levelled

`https://api.warframe.com/cdn/getProfileViewingData.php?playerId=<id>`, the
address the game uses for "view profile". No login. Under
`Results[0].LoadOutInventory.XPInfo` it lists `{"ItemType", "XP"}` for every
item the account has ever levelled, owned or not; `ItemType` is the
`unique_name` of this database. The answer comes from a CDN cache of about
240 s, so its age is the `Date` header minus `Age`.

The tool requests it once a day at most when a valid account id is set (`wft/profile/fetch.py`): one GET, 30 s timeout, a failure not retried (the
next automatic request comes 24 hours later), every request in the `fetch_log`
table. Around a dozen requests in some minutes
once returned 409, then 403, and the game refused the login for that address;
do not probe it. A saved copy of the page (the second way in) is read by
the same check.



---

## 10. Item pictures — DE's content host

`https://content.warframe.com/PublicExport<path>` (`sources.pictures_base`),
where `<path>` is the texture location from `ExportManifest.json` (kept in the
`textures` table; it carries its own content hash). Only PNG and JPEG answers of
a limited size are taken, and a redirect to another host is not followed. One GET per picture, 30 s timeout, a 0.12 s pause between
requests, only for things the inventory holds and that have no stored picture
yet (`wft/data/pictures.py`). A picture is stored once, scaled to 128
px wide.

The tool starts a run by itself (`[pictures] auto_fetch`, default on): right after
an applied inventory import, and otherwise at most once in 24 hours counted from
the last run of any kind, and only when pictures are missing. Each run is one
row in `fetch_log` (job `pictures`). A 404 for one picture (a few icons are not
on the host) is skipped and the run goes on; any other failure (no connection, a
timeout, 403, 429, 5xx) ends the run, and the next automatic one comes 24 hours
after it began; for those 24 hours an applied import starts no run either
(`pictures.refused_recently`). Only the button asks anyway.

---

## 11. Releases — GitHub's "latest release"

`https://api.github.com/repos/BriskWatchdogz1/WarframeTracker/releases/latest`
(`[updates] url`). One GET, 30 s timeout, no second attempt, the tool's user
agent (`wft/updatecheck.py`). Read by hand once on 2026-10-31: status 200,
a JSON object with `tag_name` (`v1.5`), `html_url` (the release page), `draft`
and `prerelease` (both false); only the first two are used. The tag is compared
as numbers with the running version (`wft/whatsnew.py`); a newer one is kept in
`meta` and shown as a notice, an equal or older one is silent.

The tool asks by itself (`[updates] auto_check`, default on) at most once in 24
hours counted from the last request of any kind, the button **Check for
updates** included. Each request is one row in `fetch_log` (job `update`). Any
failure (no connection, 403, 429, 404 while no release is published, an answer
that is not the expected JSON) changes nothing and is not repeated for 24 hours;
only the button asks anyway. Nothing is downloaded or installed.

