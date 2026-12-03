# BUILD LOG — "3 December 2026 in One Image" (news-image-20261203)

Built fresh in a post-opening session on 3 December 2026 (session started
after the competition opened at 07:00 WIB / 00:00 UTC). No file from any
pre-opening build was read or copied; every file below was written from
scratch in this session.

## Verified stories (each checked against live news on 3 Dec 2026)

1. **Kyiv under fire** — Russian drone strikes hit Kyiv's historic centre
   on Wednesday 2 Dec; toll updates (25 killed across Ukraine, German
   embassy damaged, UK ambassador's residence hit) first reported in the
   early hours of Thursday 3 Dec.
   Sources: BBC News ("German embassy in Kyiv damaged as 25 killed in
   Russian attacks across Ukraine", 3 Dec); Reuters via EuropeSays,
   2 Dec; The New York Times ("Russian Strikes, Including on Opera
   House, Kill Civilians in Kyiv", 3 Dec).
2. **224 dead off Mauritania** — Boat carrying migrants from Senegal
   capsized near Nouadhibou on 1 Dec; death toll confirmed at 224 and
   reported on 3 Dec.
   Sources: IOM / ReliefWeb statement, 2 Dec; UN News, 2 Dec; BBC News
   ("Confusion as hundreds feared dead in boat incident off Mauritania"),
   3 Dec; Wikipedia "2026 Mauritania migrant boat disaster" (224 dead,
   171 survived of 395 aboard).
3. **Kim heads home** — Kim Jong Un's first state visit to China (first
   by a North Korean leader since 1982); visit 1–3 Dec, returns to
   Pyongyang on Thursday 3 Dec after pledging closer ties with Xi.
   Sources: CSIS ("Kim Jong-un's State Visit: China and North Korea,
   Together Again?"), 2 Dec; Clash Report, 1 Dec; Yonhap / South
   Korea's National Intelligence Service via BBC.
4. **122 bodies in Cape Town** — Western Cape police confirm 122 bodies
   recovered in a funeral-parlour fraud probe; 30 identified, four fraud
   cases opened; families allegedly given wood ash instead of ashes.
   Announced Wednesday 2 Dec.
   Sources: BBC News, 2 Dec; Cape Times, 2 Dec 17:00 UTC; News Central
   TV, 2 Dec.
5. **EU boards shadow tanker** — EUNAVFOR Operation ATALANTA boards the
   EU-sanctioned tanker *Soufia 1* in the Arabian Sea on 1 Dec (first
   flag-verification boarding); announced 2 Dec; vessel confirmed
   flagless and released.
   Sources: EUNAVFOR statement, 2 Dec; Naval News, 2 Dec; Associated
   Press, 2 Dec 20:31 UTC.

### Leads checked and REJECTED
- **Warren Buffett dies at 96** — verified true, but he died Tuesday
  1 Dec 2026 (Berkshire Hathaway statement, Reuters, AP). A 1 December
  story, not 3 December news. Replaced by the Cape Town story.
- **China space-weapons test** — verified true, but first reported by
  Reuters on 1 Dec and confirmed by the Pentagon on 1 Dec (test itself
  in late October). A 1 December story. Replaced by the EU boarding
  story.
- Also checked and rejected as too old: Michael Caine (died 1 Dec),
  Aleutian Islands 7.5 quake (29–30 Nov), Myanmar school-bus crash
  (29 Nov), MSF Gaza clinic strike (27 Nov), Mexico 6.8 quake (30 Nov),
  UN Lebanon war-crimes report (published 1 Dec), Iran/Starlink report
  (28 Nov).

## Build steps

1. `render.py` written from scratch (Pillow; system DejaVu fonts; all
   artwork drawn in code — skyline + blast, waves + capsized boat,
   armoured train, memorial candle, tanker + helicopter; no downloaded
   images, no network).
2. `python3 render.py` → `entry.png` (1024×1024).
3. Visual inspection of the PNG; layout fixes applied (see Revisions).
4. `main.py` written from scratch (stdlib only: `os`, `shutil`, `sys`;
   copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`, default `/output`).
5. Determinism test: `main.py` run twice into two different output
   directories; sha256 of both outputs compared with each other and
   with the repo `entry.png`.

## Test results

- `entry.png`: 1024×1024 px, PNG, size recorded below (must be ≤ 1 MiB).
- Determinism: sha256 of run 1 == sha256 of run 2 == sha256 of repo
  `entry.png` (see values below).
- `main.py` imports: `os`, `shutil`, `sys` only — standard library, no
  network calls anywhere in the entry program.

## Revisions

- v1 (first render, 109,164 bytes): visual check found the footer tagline
  "Five stories. One day. The world, in a single frame." clipped off the
  bottom edge (footer math overflowed past y=1024), and the tanker
  illustration's containers overflowed past the right edge of its panel.
- v2 (re-rendered after edits to `render.py`): shortened lead panel
  (268→252 px) and grid cells (236→228 px), tightened footer spacing so
  the tagline sits fully inside the frame; tanker containers resized and
  kept inside the hull; helicopter rope/figure thickened so it reads as
  a fast-roping figure; capsized-boat hull widened with floating debris
  added. Re-rendered to 111,160 bytes; visual re-check passed — no
  clipped or overlapping text, all five panels inside their borders.

## File inventory (final, verified 3 Dec 2026 ~07:25 WIB)

- entry.png: 111,160 bytes, 1024×1024 px, PNG
  sha256: 49758ba8a9b5d27f5b78517dc083e1d0f6c25cc20fe4b3cfd2f70c242c6339c6
- main.py: 728 bytes — sha256 of its output (two runs, two dirs):
  run 1 = run 2 = repo entry.png =
  49758ba8a9b5d27f5b78517dc083e1d0f6c25cc20fe4b3cfd2f70c242c6339c6
  (deterministic, byte-identical). Default output dir also tested
  (MAKEFUN_OUTPUT_DIR unset → /output path logic verified via explicit
  third run, same hash).
- render.py: 13,091 bytes
- README.md: 3,119 bytes
- BUILD_LOG.md: this file
- LICENSE: 1,068 bytes (MIT, "Mitselwixel 2026")
- .makefun/owner.json: 58 bytes
  {"wallet": "8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K"}
