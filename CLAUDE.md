# Project preferences

Durable preferences for working on this Quarto site (maptv.github.io). Keep this file
updated as new preferences come up; don't let it grow into a changelog.

## Build environment

- Use bash (`/opt/homebrew/bin/bash`, kept current with Homebrew), never zsh, for every
  command, script, and build. The user's `.zshrc` is heavily customized for interactive use.
  `CLAUDE_CODE_SHELL` in `~/.claude/settings.json` sets this; if a session still reports
  zsh, wrap commands in `/opt/homebrew/bin/bash -c '…'`.
- The site is built with Python 3.16 (`/usr/local/bin/python3`). This is a deliberate
  choice: published code such as the dec/time `sincost` example imports `math.sinpi` and
  `math.cospi`, which exist only in Python 3.16+. Don't rewrite that code for older Pythons.
- Python cells in knitr-engine pages run through reticulate. The dec/time Python code needs
  `export RETICULATE_PYTHON=/usr/local/bin/python3` to run (it's in `~/.zshrc`, which bash
  doesn't read, so export it in the bash command that renders). The first `python3` on
  `PATH` is still miniforge's 3.15, so don't call bare `python3` to check build behavior;
  use `/usr/local/bin/python3` or `reticulate::py_config()`.
- The root `_quarto.yml` sets `freeze: true` and `cache: true`, so a project render reuses
  the frozen output and doesn't rerun the code. The variable matters only when that code
  actually reruns, e.g. when dec/time is rendered on its own or its freeze is cleared.

## Remote and mobile sessions

- If `CLAUDE_CODE_REMOTE` is set, the session runs in a claude.ai cloud container, usually
  started from the Claude app on a phone. Edit files only when the user asks for a change
  (a question gets an answer in chat, with proposed prose, tables, LaTeX, and code output
  shown there). Once a requested change is made, commit and push it to the session's
  `claude/*` branch without waiting to be told, and add it to that branch's open PR, or
  open one if there is none (the Claude GitHub app is installed). Never push to `main` or
  `gh-pages`. The user reviews and merges the PR, and a push to `main` publishes the site
  via `.github/workflows/gh-pages.yml`.
- Before every push, check the state of the branch's PR
  (`gh api "repos/maptv/maptv.github.io/pulls?head=maptv:<branch>&state=all"`). If it is
  merged or closed, bring the branch up to date with `origin/main` (merge it in, or restart
  the branch from it when everything is already merged), push, and open a new PR. Never
  assume a PR opened earlier in the session is still open: the user may merge it at any
  time, and merged branches are deleted automatically, so a push to one either strands
  commits outside `main` or recreates the branch with no PR.
- The cloud container has no Quarto, R, or `_freeze` cache, so it can't render the site.
  Don't offer a full render there; check math and run small snippets instead.
- Knitr pages (dec, dec/date, dec/time, ml/prob) are published from the markdown frozen
  in `_freeze/<page>/execute-results/{html,md}.json`, so an edit to a page's `.qmd` or to
  any file it includes (e.g. `asset/_glossary.qmd`, which every Dec page inlines) doesn't
  reach the site until the freeze is updated. In a cloud session, after every source edit
  run `python3 .github/scripts/sync_freeze.py` and commit the updated `_freeze` JSON in the
  same commit as the source. If it reports a block it couldn't apply (usually code or its
  output), say so in the PR: that page still needs a local render.
- In a Remote Control session on the user's computer, work in the working tree as usual,
  but leave staging, committing, and pushing to the user, who reviews changes in
  `quarto preview` first. Nothing goes to `main` unread.
- On a phone, keep replies readable on a small screen: short paragraphs, plain text,
  small tables, and LaTeX. Show proposed text before writing it to a file.
- In a terminal session on the user's computer (neither `CLAUDE_CODE_REMOTE`
  nor `CODESPACES` set, and not Remote Control), edit the working tree only.
  The user handles rendering, staging, committing, pushing, and publishing:
  `quarto preview` is already running (port 4444) and re-renders on save,
  and a zsh alias does the publish together with the git work. Don't run
  `quarto render`, `quarto preview`, or `quarto publish`, and don't run
  `git add`, `commit`, or `push`, unless asked in that turn. Reading the
  running preview (e.g. with Playwright for the mobile-layout check) and
  running small code snippets are fine.

## Codespaces

- If `CODESPACES=true`, the session runs in a GitHub codespace, usually opened
  in a browser on a public computer. The Build environment paths above don't
  apply: the shell is `/bin/bash`, and Python 3.16 is `/usr/local/bin/python3.16`
  (set as `RETICULATE_PYTHON` by the devcontainer).
- Work on a branch, never `main`. Commit and push to that branch only when
  asked in that turn; the user reviews the PR from their phone before merging.
- The user previews via the forwarded port 4200, which must stay Private.
  Don't change port visibility.
- Never print tokens or secrets in output; the screen may be visible to others.

## Mobile layout

- The page body must never be horizontally scrollable on mobile devices. This is a hard
  requirement, not a nice-to-have — verify with `document.body.scrollWidth` vs
  `window.innerWidth` at a narrow viewport (~380–430px), not just a visual glance.
- Other individual elements (equations, wide tables, code blocks) are allowed to scroll
  horizontally *within themselves* (e.g. via `overflow-x: auto` on their own wrapper) when
  their content is genuinely wider than the page. That's fine — it's only page-level side
  scrolling that must never happen.
- `overflow-x: hidden` on `<html>` alone is not sufficient to guarantee this — `<body>`
  needs it too, since a descendant's escaped overflow can inflate `body`'s scrollable area
  independently of `html`'s clipping. Both are set in `asset/style.css`. On `body` use
  `overflow-x: clip` (with `hidden` only as a fallback line before it), never `hidden`
  alone: `hidden` on both `html` and `body` turns `body` into a scroll container, which
  breaks the sticky margin TOC (it scrolls away with the page instead of staying in view).

## Article structure (dec, dec/date, dec/time)

- `index.qmd` holds only text, tables, tabsets, equations, and small OJS input cells that
  have no plot of their own. Plot cells (plus the inputs that drive them) go in `_*.qmd`
  partials pulled in with `{{< include >}}`; shared OJS definitions and CSS go in the
  article's `_index.qmd`, included at the end of `index.qmd`.
- An OJS name may be defined only once across `index.qmd` and everything it includes;
  a second definition is a runtime error.
- Every display equation gets an `{#eq-…}` label.
- Single range inputs use `//| class: slider` so they share the /dec slider layout.
- Inputs in /dec share one compact style: no form margin, line height 1, 4px between
  stacked inputs, and 0.5em below the last one (map controls `.marginInputs`, color
  controls `.colorInputs`, and `div.cell.slider`/`.radiobuttons` in `dec/_index.qmd`).

## Content edits

- Don't touch prose in `*.qmd` files unless the change actually requires it. CSS/JS/config
  fixes are strongly preferred over rewriting article text.
- When suggesting that a citation is missing, supply the citation itself as a ready-to-paste
  entry in the format of `asset/ref.yml` (the site bibliography; `issued` uses Dec
  `literal: year+day` dates), not just "add a citation".
- Citation style is intentional: narrative `-@key` when the author is named in the sentence,
  parenthetical `[@key]` when not. Don't flag the mix as inconsistent; do flag a sentence that
  breaks this rule.
- Dec and ISO 8601 both use astronomical year numbering (1 BC = year 0000, earlier years
  negative). Treat ISO 8601 as the reference for Gregorian dates.
- Dec articles deliberately coin or repurpose terms (e.g. "ISO month date" as the counterpart
  of "ISO week date", "half domino" for the 0–6 dow glyphs). Flag a term only if it is wrong
  or ambiguous in context, not merely nonstandard.
- Acronyms in Dec articles are explained by tooltips and links to the glossary at the end
  (`asset/_glossary.qmd`), so don't suggest per-section "terms introduced" recaps. Do check
  that every `[abbr](#id)` link actually has a glossary target.
- Glossary links and backlinks are not prose changes: adding or fixing them (linking a bare
  `[mj]{.tool …}` as `[mj](#mj)`, or putting a backlink id on a term's first use) is fine
  even when told not to alter the text. Glossary work is delegated to Claude. Convention:
  the text links an abbreviation to its glossary entry (`#mj`), the entry links back to
  the term's first use on the page, which carries the long id (`{#millijing .tool …}`),
  and `asset/glossary.js` sends a backlink to another article when the page lacks it.
  A term that is useful in the text but isn't part of Dec (e.g. "days in month", dim)
  gets a tooltip, not a glossary entry.
- Day/year units in Dec articles: write "🝰" (linked like `[🝰](#d){.tool …}`) for a measured
  amount or duration after a numeral ("59 🝰 long", "shifts by 1 to 6 🝰"); spell out "days"
  in relative-time phrases ("N days ago", "in N days", "days since/until", "N days before")
  and when counting specific days as items ("the first 4 days of the year"); always "1 day"
  and spelled-out numbers ("a day or two"). Years follow the same rule: "y" (linked like
  `[y](#y){.tool …}`) after a numeral ("25 to 45 y"), "years" in relative-time phrases.
  Always spell out "weeks" and "sols".
- Plurals in Dec articles: acronyms are never pluralized in the text, but their tooltip
  shows the plural expansion when the context is plural ("3 [tzo](#tzo)" with tooltip
  "time zone offsets", never "tzos"). Zem is itself an acronym (zone equatorial meter), so
  it never takes an "s", prefixed or not: "2 magnazem" means 2 thousand zone equatorial
  meters. Orth (𝜏r, short for orthodrome), vel (ωr, short for vēlōcitās), and tar (short
  for tarditās) are invariable too: "2 magnaorth" is 2000𝜏r, never "magnaorths" or
  "milivels". They replace the retired names taur, omegar, and upsilonr. Transliterated foreign
  words are also invariable: jīng, wěi, and xún never take an "s". The perbeat (p) is a
  rate, like "per beat" or "hertz", so it is invariable too ("380 perbeat", never
  "perbeats"), as are quotidie and its prefixed forms (lakhaquotidie, magnaquotidie) and the semuncia ("24 semuncia"). The short names of turn
  multiples and submultiples are like abbreviations, so they are invariable too:
  cott, dek, dec, cent, mil, sec, nan, xún, cotta, magna, magn, ayuta, ayut, alpi, alp, lakha, lakh, lili, lil, heh,
  hauh, kek, kauk, zen, nona, non, deka, deci, heha, hauhi, keka, kauki, zena, zemi, nani, pent, penta, and the rest ("4 cent", never "cents"). Season is an English
  word, so it pluralizes ("2 seasons"), but its symbol S does not. Naturalized English words with Latin or Greek roots
  (turn, beat, degree) pluralize normally.
- Acronym length: Dec aims for three-letter name acronyms (doy, tod, Gez, Jab, Gab, Cab) and two-letter
  unit symbols (a prefix letter plus a unit letter: Mz, dz, Hg); the single-letter prefixes
  never need to combine (no centimilli), so two letters suffice. The letters of a name
  acronym stand for words, not unit symbols (the o in 🝰oy and doy is "of", not the orth),
  but a name that can take a prefix must not start with a Dec unit letter: Mgez would
  read as Mg (egg) + ez and Hgez as Hg (keg) + ez, hence Gez with a capital G.
  Two letters are a prefix and a unit (dz, Mg); three are usually an acronym (doy, tod,
  tzo) whose letters need not be prefix and unit symbols. This is why doy and tod can be
  the typable forms of 🝰oy and to🝰.
- Acronym case: acronyms Dec coins are all lowercase (🝰oy, to🝰, tzo), except Gez, Gab,
  Jab, and Cab, whose G is the grav, J the joule, and C the coulomb; external acronyms
  keep their standard form (UTC, HSL, HSV, RGB, ISO, JDN, BMI). This applies to link text
  and tooltips, not to anchors like `#utc`. Case can tell them apart: Dec's bpm (beats
  per miliday) vs. the external BPM (beats per bem). Beats per minute (the Dec minute)
  are bp′ (with a prime). Don't use ‰ as a symbol: once per miliday is `Mq`.
- Minus vs. negative: in prose, the binary minus is `&minus;` (as wide as a plus sign in
  every font) and the unary negative sign is a plain hyphen (`-365`), matching
  `\text{x} - \text{y}` vs. `\text{-y}` in LaTeX. Don't use `[-]{.mono}`.
- Retired names: longitude is in wěi (`w`, `dw`, `mw`), not parallels/λ; latitude is in
  jīng (`j`, `dj`, `mj`), not meridians (`m`, `mm`) or φ, but geographic terms like "prime
  meridian" and "quarter meridian" stay; "parallel" is fine for explaining what a wěi is,
  and parallels are "circles of latitude", never "lines of latitude"; "lines of longitude"
  is fine for the ten half-circle lines that separate the Dec time zones (ten full circles
  would make only five lines), so don't swap it for "meridian", which can mean a half or a
  full circle; days in the year is `syl`, not `n` (`n` is the 10^-9 prefix); the inverse of a beat is
  the perbeat `p` (glossary `#p`, first use `#perbeat`; `#Lq` is its own entry, first use `#lakhaquotidie`; b flipped top to bottom), also written `Lq` (lakhaquotidie, 10^5 q), not `þ` or `iob`; the 400-year period
  is a quadricentennial (`Qoe`, `yoQ`, `doQ`), not a cycle (`coe`, `yoc`, `doc`), because
  Hinnant calls it an era; the 467-day Decyther period is a hexadecimester (`doh♀`, `q♀oh♀`,
  `🝱oh♀`, `boh`), not a cycle. Every Venusian period acronym is written with a ♀ subscript
  (`doh~♀~`, `doq~♀~`, `boq~♀~`, `q~♀~oh~♀~`); those that clash with an Earth one link to a
  `…venus` glossary id (`#dohvenus`). The era stays open-ended (`doe`, `yoe`, `boe` count from
  the Dec epoch and never restart); 10^4 years is `Ay`, and the digits of a year number are
  AMCDy (10^4 years, millennium `My`, century `Cy`, decade `Dy`, year).
- Prefix ladder: each power of ten has one letter, uppercase for the multiple and
  lowercase for the submultiple; the stroked forms are general turns and the plain
  letters are prefixes and day units:

  | power | × turn | ÷ turn | × | ÷ | × name (table) | ÷ name (table) | mnemonic |
  |---|---|---|---|---|---|---|---|
  | 10^±1 | Đ | đ | D | d | deka (dek) | deci (dec) | SI deca (NIST deka) and deci |
  | 10^±2 | Ȼ | ȼ | C | c | cotta (cott) | centi (cent) | Cottus, one of the hundred-handed Centimanes of Greek and Roman myth; Roman C |
  | 10^±3 | M̸ | ₥ | M | m | magna (magn) | mili (mil) | Latin great and mille; Roman M |
  | 10^±4 | Ⱥ | ⱥ | A | a | ayuta (ayut) | alpi (alp) | Sanskrit myriad; Hebrew arba (אַרְבַּע), four, for four zeros; Sanskrit अल्पक (alpaka), minute, and Polish alpaki, of an alpaca (an alpizem, 10^-4 z, is about a coarse alpaca hair) |
  | 10^±5 | Ł | ł | L | l (also ℓ) | lakha (lakh) | lili (lil) | Sanskrit लक्ष, lakh; Lilliputian, Scandinavian lille/lilla (little), 粒 (lì) grain |
  | 10^±6 | Ħ | ħ | H | h | heha (heh) | hauhi (hauh) | Heh and his consort Hauhet (Egyptian Ogdoad; Heh's figure was the hieroglyph for a million); hexa, six zeros; half a dozen; hanza, the Witcher's group of six |
  | 10^±7 | Ꝁ | ꝁ | K | k | keka (kek) | kauki (kauk) | Kek and his consort Kauket (Egyptian Ogdoad, darkness); also koṭi (Sanskrit crore) |
  | 10^±8 | Ƶ | ƶ | Z | z | zena (zen) | zemi (zem) | zenzizenzizenzic (Recorde's eighth power); zem = 10^-8 o, so zo = z |
  | 10^±9 | Ꞥ | ꞥ | N | n | nona (non) | nani (nan) | Latin ninth (nine zeros); nani from Greek nano, dwarf |

  Turn digits: ꞤƵꝀĦŁȺM̸ȻĐt.đȼ₥ⱥłħꝁƶꞥ. Metric prefix names are retired except deci and centi; deca and
  milli are respelled deka and mili. Every long name is its short name plus a for
  multiples (deka, cotta, magna, ayuta, lakha, heha, keka, zena, nona, and penta for 5)
  or i for submultiples (deci, centi, mili, alpi, lili, hauhi, kauki, zemi, and nani): dek/deka, mil/mili, lakh/lakha, hauh/hauhi. Prefixed units follow the
  prefix spelling everywhere in Dec (miliday, liliday, lakhaquotidie, dekaday), but SI
  units keep SI spelling (millimeter, milliliter, SI milliseconds). Tables tbl-sub and
  tbl-mul have name, prefix, symbol, and value columns. Their general turns are the dekaturn Đ (dek for short) and
  deciturn đ (dec for short) (`#Dt`, `#dt`; first uses `#dekaturn`, `#deciturn`), and as prefixes they make D🝰
  (dekaday, dek for short), d🝰, Ds, ds, Dz², dz, dj, dw, dꭓ. A lone d is the deci prefix, never
  the day, which is 🝰 (q, the quotidie, is an upside-down d). Xiǎo (ӿ) and the turn Ӿ are
  retired; xún is only X, the ten-day calendar group (🝰oX, PoX, Xir), never a prefix or a
  turn. Only C and M are Roman numerals now. The long names are the prefixes; the short names
  stand alone, without a unit, and mean general turns (the 100-day group is the season, S, not a cot). Cot is also the usual abbreviation of cotangent; where
  the two could clash, write cotangent as 1/tan(x) or tan(x)^-1, since it is the
  multiplicative inverse (reciprocal) of tangent. Each pair sets a big or plentiful name against a small one. A prefixed unit
  joins the name to the unit: deciday (d🝰), hauhiday (h🝰), magnazem (Mz), cottazem (Cz),
  dekasecond (Ds), magnagrain (Mg), hehagrain (Hg), magnaorth (Mo), nonaorth (No), hauhiorth
  (ho), magnaquotidie (Mq), liliwěi (lw), liliday (l🝰); alpiday (a🝰; its short name is alp, as dec/time says), and the beat (b) is a synonym of the liliday. B and b are not prefixes: B is
  the bimester and b the beat, and p (the perbeat, also Lq) is the inverse of b; P and p are likewise unrelated (pent and perbeat). S and s are unrelated in the same way: S is the season (100 days) and s the second, even though a season is 9 million seconds, as a bimester is 5.9 or 6 million beats. The /dec code examples name the Lq function `lakhaq`. Short turn names, used in tbl-sub and tbl-mul (the text uses the long names as prefixes): dec (đ), cent (ȼ), mil (₥), alp
  (ⱥ), lil (ł), hauh (ħ), kauk (ꝁ), zem (ƶ), nan (ꞥ); dek (Đ), cott (Ȼ), magn (M̸), ayut (Ⱥ),
  lakh (Ł), heh (Ħ), kek (Ꝁ), zen (Ƶ), non (Ꞥ), pent (Ᵽ). Xún (旬) uses the standard pinyin spelling;
  the former spelling xiún is retired, and anchors spell it xun (`#X`, first use `#xun`; `#dayofxun`). Other kept names: hour, minute, second, om, the day groups xún (X) and season (S), and parhau (parallax hauhet; also Welsh for "to
  endure"). Days take explicit prefixes:
  d🝰, c🝰, m🝰, a🝰, l🝰, h🝰, n🝰, and D🝰 (anchors `#Dd`, `#dd`, `#cd`, `#md`, `#ad`, `#ld`, `#hd`, `#nd`).
  Prefixed units: Dz², Ds, Cz, Mz, Mg (1000 g, an egg), Mo, Mv, Mq, Hg (10^6 g, a keg), No;
  dz, dj, dw, ds, dꭓ, lw, l🝰, ho, hw, h🝰, no. Retired names: copia and cop (now cotta and cott); cot (C) for the 100-day group (now the season, S: `#S`, first use `#season`; `#dos`, `#pis`, `#nis`); the short names hau, kau, cot, mag, lak, and alpak (now hauh, kauk, cott, magn, lakh, and alp); alpaki, laksa, lilli, milli, and deca as prefixes. Retired symbols: Đ for Dec (now the dekaturn; write "Dec"), xiǎo ӿ and the
  ten-turn Ӿ (now đ and Đ), arcbeat `a` and
  milliarcbeat `ma` (a lil of a circle is ł; of a wěi, lw), line `l`/`ł` (now lili), ayut and akari (now
  alpi), bulk `Ƀ`/`ƀ` (now lakha Ł and lil ł), the ell ℓ (now cubit 𓂣),
  `ꝑ` (the perbeat is a plain p), the pemp `ᵽ` and its prefix pempti (p is the perbeat), mic `µ̸`, ॐ̵ (now ꝁ), the turn 🝮 for heh, heh as the 24-per-day hour (now the semuncia 𐆒; heh is only the short name of heha, Ħ), ↂ̵, Ø, Ǥ, ‰, K and H as kilo and
  hecto. The year digits are AMCDy (Ay 10^4 y, My, Cy, Dy, y). Beyond 10^±9 the
  glossary keeps only multiples whose symbols clash with nothing: ter `Ŧ` (the one in
  tbl-mul; heha, nona, and ter recall 6, 9, and 12 zeros), exa `Ɇ`, yot `Ɏ` (not yotta, to match rot; id `#yotta`, since `#yot` is the
  year of tricennium, whose acronym is yoﾵ), and rot `Ɍ`. There are no submultiples below
  10^-9 and no pet, zet, or quet: pic, femt, att, zept, yoct, ront, quect, pet, zet, and quet
  are retired because their symbols differed from Dec ones only by a stroke (a̸/ⱥ,
  z̸/ƶ, Z̸/Ƶ, Ꝗ/Q). Ᵽ is now the pent; it has no stroked inverse. The glossary also keeps the binary mabi `㎆̵`
  (magna binary, 2^10 t; the megabyte symbol), hebi (heha binary, 2^20), and nobi (nona
  binary, 2^30); hebi and nobi have no symbols and stay out of tbl-mul. Anchors follow
  the current names, with no leftovers from retired ones (xiao, xiun, taur, omegar,
  upsilonr, milli, lilli, alpaki, laksa, cot): a glossary entry's id is its symbol in ASCII
  (`#Mz`, `#ho`, `#dd`, `#dz3`, `#Dz2`, `#S`, `#X`, `#P` for the pentaday ⬠, `#p` for the
  perbeat, `#tar` for ʌ, `#parhau`) or, for a unit with no ASCII symbol, its name
  (`#liter`, `#semuncia`); a turn multiple or submultiple is its letter + `t` (`#dt`,
  `#ct`, `#mt`, `#ht`, `#kt`, `#nt`, `#Xt`, `#Ct`, `#Mt`, `#At`, `#Lt`, `#Ht`, `#Kt`,
  `#Zt`, `#Nt`, `#Tt`), and the first use in the text carries the spelled-out name
  (`#magnazem`, `#season`, `#parallaxhauhet`, `#ayutaturn`, `#hauhiorth`, `#deciday`,
  `#decioctave`, `#velocitas`, `#tarditas`; SI units take si: `#sikilometer`). Renaming an
  anchor means updating every link to it, the glossary backlink, and the frozen markdown. The stroke may be dropped when the bare letter is the same unit applied
  to days (M̸→M, a magna of days; submultiples of a day take explicit
  prefixes, so đ and ł become d🝰 and l🝰, not d and l), or is not a Dec unit. A stroke alone is too easy to miss, so no stroked symbol may share
  its letter with an unrelated Dec unit; such a symbol is retired, not kept with its stroke.
- Dec and dec: the measurement system is named after its eponymous prefix, dec, the short
  name of the deciturn. Both are pronounced det͡s (IPA), дэц in Cyrillic. Dec is always
  capitalized for the system and dec is always lowercase for the deciturn, even at the
  start of a sentence: "Dec is a measurement system." but "A dec is a deciturn."
- Letters: 🝰 day, q quotidie (once per day, 1/🝰; Mq once per m🝰; p perbeat = Lq = 1/b = 10^5 q), b beat (a liliday, not a prefix),
  o orth (orthodrome), t turn, f inverse turn, v vel, ʌ tar, 🜃 grav (gravitās; 18.3 mv/b,
  rounded standard gravity; U+1F703, the alchemical earth; `#grav`, first use `#gravitas`;
  invariable like vel and tar; also written G, its typable form, as f is for ꊰ and l for ℓ),
  z zem,
  y year, w wěi, j jīng, u ounce, g grain or drop, r rose, s second, e egg, i inch, ꭓ octave
  (Latin chi U+AB53, `#chroma`; decioctave dꭓ, `#dchroma`), 🝮 hour (1/25 🝰, U+1F76E; as a
  turn 🝮̵), ′ minute, 🝱 month, ⬠ pentaday. A day and a year are each one turn of
  the Earth, so they stay lowercase; groups of days or years are uppercase or symbols:
  pentaday ⬠ (acronyms use P: PoX, PoB, Pir, 🝰oP), week W, xún X, month 🝱, bimester B,
  season S, tricennium ﾵ (halfwidth Hangul sios), quadricentennial Q. Acronyms: 🝰oW, boW, Woy,
  Wo🝱, 🝰o🝱, bo🝱, 🝱oy, y🝱d, 🝰oB, boB, soB, PoB, 🝰oQ, yoQ, Qoe, 🝰oﾵ, yoﾵ, 🝰oX, piX, niX, miX,
  Xir, 🝰oS, piS, niS (every "day of …" acronym starts with the day symbol 🝰, which has no case, so it is
  the same at the start of a phrase: "🝰oW 0", "🝰o🝱 1", "🝰oX 3"; the night arc acronyms are 🝯aw and 🝯ah (🝯, U+1F76F, the alchemical night);
  to🝰 (time of day) ends
  with it too, as do pi🝰, ni🝰, and mi🝰 (positive, negative, and mixed integer 🝰oy); other
  acronyms whose d is not the day keep it). doy and tod are the typable forms of 🝰oy (day of year) and
  to🝰 (time of day), with their usual meanings and the anchors `#doy` and `#tod`; the
  deciday versions, rarely needed, are d🝰oy (deciday of year) and tod🝰 (time of deciday). The day needs its own symbol 🝰 so that D and d stay free for deka
  and deci, the pair whose pattern every other prefix pair continues. Anchors, equation
  and section ids, OJS identifiers, CSS classes, and code keep the old lowercase names
  (`#dow`, `#eq-moy`, `#eq-pih`, `dob`, `decDoxGrave`). "days in month" is di🝱
  (a tooltip). The 24-per-day hour, minute, and second are the semuncia 𐆒 (`#semuncia`, first use `#semunciahour`), bem, and sis (1/86400 🝰);
  s is the Dec second (1/90000 🝰). Don't use bes; hms, hod, moh mean the conventional triplet.
- The day 🝰 and the cubit 𓂣 are bold: `asset/style.css` bolds their links (`#d`, `#ell`,
  and every `[🝰]{.lower}` inside a prefixed-day link), and equations write `\mathbf{🝰}`.
- Symbols and fonts: the inverse turn is the Yi syllable ꊰ (with `.big`) or f, both linked
  to `#f`. The cubit (from elbow, 10/9 z) is the Egyptian hieroglyph 𓂣 (U+130A3,
  a forearm with the palm down; id `#ell`); it was the ell ℓ, and ℓ is now another way to
  write l (lili) that keeps it apart from 1 and I, just as ꊰ is for f. The cubit
  is a unit, not a prefix, and stays out of tbl-sub and tbl-mul (1 𓂣/s = 1 mv; 1 𓂣/b = 1 knot, and a nautical mile is 4000 𓂣, 10/9 miles, so that 1 knot is 1 nautical mile per 🝮; the arcminute is retired, since 1/22500 turn would make 60 arcminutes 0.96°; `#knot`, `#nauticalmile`). The om (orthodrome meter, 10 z = 4 sim) is ॐ
  (`.mono`, `#om`). The pent (5 t; prefix penta, letter P, as in the
  pentaday) is Ᵽ (`#Pt`, first use `#pent`); it is only in the glossary, not in tbl-sub/tbl-mul or the /dec text (it
  will matter in dec/date). The pemp (ᵽ, 1/5 t) and its prefix pempti are retired: p is the perbeat. Min is ′̵ (1/1500 t), sec ꟍ (1/90000 t); ħ is 10^-6 t, not an hour.
  Fonts: `DecTurn` and `DecTurnMono` in `asset/style.css` (DejaVu Sans subsets built by
  `.github/scripts/build_turn_fonts.py`, which also draws ꟍ and ꞙ) must cover every stroked
  letter in the ladder; `.github/scripts/build_symbol_fonts.py` builds the ﾵ subset (Baekil
  family), the `Alchemy` subset (🝱, 🝮, 🝯, 🝰, 🜃, Noto Sans Symbols), and the cubit 𓂣
  (Noto Sans Egyptian Hieroglyphs, in the Alchemy family, narrowed into the 0.6 em cell); the
  Alchemy subset also holds the scales ⚖ (U+2696, text glyph for VS15), and the semuncia 𐆒
  (U+10192) is a Noto Sans Symbols 2 subset in the Alchemy family, scaled like 🝰; FreeMonoSym has ⬠; the binary
  prefix ㎆ comes from the Baekil subset (U+0335 bar by `stroke_binary_font.py`). An SI unit is
  `si` + its SI symbol (`sim`, `sikm`, `sicm³`, `sikm/h` per Dec hour, `sig`, `sikg`, `sil`,
  `siml`, `sis`, `siN`, `siJ`, `siW`; ids `#sikm`, `#sicm3`, `#siN`). Force, energy, and
  power units are grav-based. Force: gravegg `Ge` (e&times;🜃, the weight of an egg, 0.628 siN;
  `#Ge`, first use `#gravegg`; mnemonic German Gewalt); the newton is 1.6 Ge, the weight of
  100 grams, 1.004 siN; `#newton`, glossary only, no symbol; Ge stays the main unit of force. Jerk: grav a beat `Gab` (🜃/b; `#Gab`, first use `#gravabeat`; mnemonic "that
  jerk sure has the gift of gab"). Energy: grav egg zem `Gez`, also written 🜃ez (Ge&times;z,
  0.251 siJ; `#Gez`, first use `#graveggzem`; Gez is typable, 🜃ez stands out; mnemonic: Gez
  sounds like "gas", and stepping on the gas pedal spends energy); joule `J` (4 Gez, 1.004 siJ;
  `#J`, first use `#gravjoule`; J and j, the jīng, are unrelated like B and b); calorie (4 J,
  16 Gez, 4.02 siJ, warms 15 g of water by 1 °C at about 17 °C; a food Calorie is 1000
  calories; `#calorie`, first use `#gravcalorie`; no symbol, since "cal" reads as prefixes).
  Power: watt (1 J per Dec second, 3.6 Gez/b, 1.046 siW; `#watt`, first use `#gravwatt`) and
  joule a beat `Jab` (1 J/b, 4 Gez/b, 10/9 watt, 1.162 siW; `#Jab`, first use `#jouleabeat`;
  a 2000-Calorie day averages 80 Jab). Jab and Cab are the defaults (both based on b); the watt and
  ampere are redefined alternatives (based on s), and the ohm is 1 volt per ampere, so Ohm's law takes
  amperes. #sec-fep explains the 18.3 tradeoff: weight and lifting need no factor, but kinetic energy in
  Gez is m×v²/36.6 (e, mv); the coherent e×z²×p² units fit mv but mean giving up Ge and Gez. Patterns: 1 calorie = 4 J = 16 Gez (like 1 z = 4 sidm
  = 16 i). Gez, Gab, and Jab are capitalized (G is the grav, J the joule) so prefixed forms
  read one way (MGez, not Mg + ez). "A"/"an" can replace "per" in Dec names, as in "60 miles
  an hour" (Jab, Gab, Cab); more names may follow this pattern. The ab in these names is not the
  alpibeat, which can be written as a naniday instead. The coherent forms use e, z, and p
  with exponents (Ge = 18.3 e&times;z&times;p², Gez = 18.3 e&times;z²&times;p², Jab = 73.2 e&times;z²&times;p³; 1 🜃 =
  18.3 z&times;p²), never letter strings like "zzepp", which read as prefixes (zz = zemizem).
  Products of units take `&times;` in prose and `\times` in LaTeX, as products of numbers do
  (e&times;🜃, 16&times;10^3^); the user dislikes the look of `&middot;`, so never use it. SI case is kept after `si`, and the plain SI column
  of `_kegtable.qmd` stays SI. µ (U+00B5) appears only in SI units (si&micro;l); the Greek
  μ (U+03BC) is the base24 digit 11.
- Mass and volume: `g` is both the grain (granum) and the drop (gutta), and almost every
  Dec unit measures both mass and volume (the weight or volume of that much water). Only
  the pound (8000 g of mass) and the pint (8000 g of volume) split them. Where a number of
  grains or drops could be either, mark a volume with the cube 🟶 (U+1F7F6, transparent cube, Unicode
  18; `#cube`, first use `#volumecube`) and a mass with the scales ⚖︎ (U+2696 + VS15;
  `#scales`, first use `#massscales`): "🟶: 4000 g" and "⚖︎: 2100 g" for a cup of flour. A
  volume can also be written in cubic centizem (500 cz³). 🟶 is drawn by
  `.github/scripts/build_symbol_fonts.py` (`AlchemyCube.woff2`), since Noto lacks it. No letter
  marks a volume: W is the week, and V differs from v (the vel) only in case. The quart (16000 g)
  is also the liter and the magnatad (1000 tads); like grain and drop, these are synonyms.
  A liter is 64 tablespoons, 32 ounces, 16 eggs, 4 cups, or 2 pounds. The hexayutagrain (hag),
  its prefix hexayuta, and the kebigram are retired; use the liter instead. Ladder:
  smidgen 2, pinch 4, dash 8, tad 16, barspoon 32, teaspoon 64 (each half the next), then
  tablespoon 250, ounce `u` 500 (`#u`; never `℥`), egg `e` 1000 (dz³, Mg), cup 4000, pound or
  pint 8000, quart 16000, gallon 64000, keg 10^6 (z³, Hg), ton 16×10^6 g. There is no tun, dram,
  or scruple, and the wine glass is only a linked comparison, not a unit. /dec shows them in one 3-column table (`_massvolumetable.qmd`,
  `#tbl-massvolume`, 20 rows in grain, egg, and keg groups): the first column gives the fold
  change against the US unit it names (US mass values for the grain, ounce, egg, pound, and
  ton; US volume values otherwise). From the quart down the table, counts have no spaces so
  each cell fits on one line on mobile: powers of ten in the grain column (`16&times;10^3^`)
  and powers of two in the SI column (`2^10^`, `2^6^&times;10^3^`). The barspoon row reads
  bar🥄, like tea🥄 and table🥄. The speed table uses the unit symbols (inches/s, miles/🝮,
  sikm/🝮); a mile per hour is written m/🝮.
- Liter and gram: Dec redefines both. A liter is exactly 1 quart (4 cups, 16 eggs, 16000 g,
  1.024 sil) and a gram is exactly 1 tad (16 g, 1.024 sig); ids `#liter` and `#gram`, first
  uses `#decliter` and `#decgram`. Neither has a symbol (l is lili, g the grain or drop). The
  bare words "liter" and "gram" therefore mean the Dec units, so always write "SI liters",
  "SI milliliters", and "SI grams" for the SI ones, repeating SI after "or". Quart, liter,
  and magnatad are synonyms; there is no Dec kilogram.
- The 1, 4, 16 pattern (`#sec-ofs`): 1 z = 4 sidm = 16 i; 1 mile = 4 Mz = 16 sihm;
  1 calorie = 4 J = 16 Gez; 1 liter = 4 cups = 16 e; 1 z of water = 4 magnapascals = 16
  inches of water. A calorie lifts a liter or quart of water 1 z, a J a cup, a Gez an egg.
  `dec/_ofstable.qmd` (`#tbl-ofs`) lists every example; only exact chains of units that people
  already use belong in it (4 teaspoons are 256 g, not a 250 g tablespoon, so that chain is out).
- Pascal: Dec redefines it as 1 milijoule per liter (0.25 Ge/z&sup2;, about 0.98 siPa; `#pascal`,
  first use `#decpascal`; no symbol, since P is the pent). 1000 pascals is a magnapascal (1 J
  per liter, 0.25 z of water), not a kilopascal, since kilo is retired. It isn't 1 newton per
  square SI meter, because a liter isn't a cubic SI decimeter.
- Bar and atmosphere are synonyms (100 magnapascals, 25 z of water; `#bar`, first use
  `#decbar`); "standard atmosphere" (1.033 bars) always keeps its full name. A psi is 8192
  pascals. Pressure units are described in text (`#sec-pba`), not in a table. In general,
  prefer one unit with synonyms over several units that differ by a small amount.
- Gez measures both energy and torque; context tells them apart, e.g. "in terms of torque, a
  foot-pound is exactly 6 Gez". Water has a density of 1 (g/cz³, e/dz³, keg/z³), flow rate is
  in liters per beat, momentum in e&times;mv, and sunlight intensity in Jab per z².
- Electrical units (`#sec-vao`): Dec redefines the coulomb so that 16 coulombs are the charge of
  exactly 10^20 electrons (6.25 × 10^18 each, 1.0014 siC). The ampere is 1 coulomb per Dec
  second (1.043 siA), the volt 1 J per coulomb (1.003 siV), and the ohm 1 volt per ampere
  (0.961 siΩ). They have no symbols (C is cotta, A ayuta, and V differs from v, the vel, only in
  case), so spell them out; never write `Cb`, which reads as a cottabeat. The SI ones are siC,
  siA, siV, and siΩ (`#siohm`). A coulomb a beat is a `Cab` (10/9 ampere, 1.159 siA; `#Cab`,
  first use `#coulombabeat`; mnemonic: a cab carries passengers and charges them), and
  Jab = volt × Cab, as watt = volt × ampere. Cab can't be misread as prefixes, because Dec never
  stacks them. An ampere-hour is 3600 coulombs in both systems, so it differs from SI by only
  0.14%. An ampere per beat has no name. Ohm and om (ॐ) are told apart by spelling and context.
- Exact definitions (`#sec-gek`): 1 z = 0.4 sim, 1 e = 64 sig, and 1 🝰 = 86400 sis.
- Mole (`#sec-mam`; `#mole`, first use `#decmole`; no symbol): as many particles as there are
  daltons in a Dec gram, 1.024 SI moles, about 6.167 × 10^23, not a round 6 × 10^23
  or the 6.161 × 10^23 that would make a mole of water exactly 18 grams. The mole,
  gram, and liter all grow by 1.024, so grams per mole, moles per liter, and pH keep their
  familiar values (a mole of water is 18.02 Dec grams).
- Candela and lumen (`#sec-cll`; `#candela`, `#lumen`; no symbols) are unchanged from SI; a Dec
  watt of green light is 714.4 lumens instead of 683. Illuminance is in lumens per z²
  (exactly 6.25 SI lux). The kelvin (`#kelvin`; no symbol, since K is keka)
  and °C (`#sec-tah`) are also unchanged. `#sec-sbu` (`_basetable.qmd`) lists what Dec does with
  each SI base unit.
- Solid angle (`#sec-tss`; `#sphere`, first use `#decsphere`; no symbol): the unit is the sphere,
  2𝜏 = 4𝜋 steradians, the solid counterpart of the turn. The candela stays 1 lumen per steradian.
- Loudness (`#sec-dal`; `#decibel`, first use `#tenthbel`): the decibel is unchanged, since it is a
  ratio. Spell it out: B is the bimester, so dB would be a tenth of a bimester. 0 decibels is
  the usual 10^-12 siW per square SI meter, and 120 decibels is about 0.14 Jab per z².
- Energy bills (`#sec-coe`): spell out "1000 watt-hours" (3.6 million J, exactly 36 Jab for 1 day);
  never "kilowatt-hour", since kilo is retired.
- Farad and henry are only in the glossary (`#farad`, `#henry`; no symbols: f is the inverse turn and H
  is heha): a farad is 1 coulomb per volt (0.999 siF) and a henry 1 volt second per ampere
  (0.923 siH), both based on the ampere and s, like the ohm.
- Horsepower and tonne are only in the glossary (`#horsepower`, `#ton`; no symbols): a horsepower is 640 Jab (160 calories
  per beat, 744 siW), and the tonne (metric ton) is the same unit as the ton (1000 liters).
- Partly collapsed tables: `asset/collapse.js` (with CSS in `asset/style.css`) hides rows
  whose first cell has `.more` in a table div with `.collapsible`, behind a "Show all"
  button; a table partial loads it with a raw-HTML `<script>`. No table uses it now: the
  user prefers full tables (about 20 rows) where the full list shows a pattern.
- Audience: Dec articles are written for Dec users. Dec replaces much of the metric
  system and openly redefines units, so don't cater to readers of other systems or teach
  them the system they already use (no conversion cheat sheets). Redefined units take
  their plain names without "Dec": mile, inch, pound, ounce, grain, hour, minute,
  second, and so on (1 mph, a mile per hour, = 1 mv). The conventional time units are
  the semuncia (𐆒), bem, and sis. Only when a non-Dec unit must be named, call it US customary, e.g.
  US customary mile (ucm). Exceptions: /dec keeps "16 Dec inches", "15625 Dec grains",
  and "a Dec liter", which contrast Dec units with SI ones (and the inches come
  before the paragraphs on redefined units). The glossary describes speeds in Dec terms
  (1 Mv = 1000 orth per day, 1 Mo per day), never with SI-prefixed meters such as
  megameters per hour or gigameters per hour.
- Clashes with other systems are intentional, not problems to flag: `Mg` is 1000 grains
  (an egg), not the megagram, and Dec has no kilogram (the closest mass is that of
  a liter of water, 16 Mg); `o` is the orth (𝜏r, short for orthodrome, a full circle; anchor `#o`; never `c`),
  and the c in E = mc² is a constant, not a unit (the speed of light is `sol`).
- The mod operator is written as a minus joined to a left floor (x − y⌊x/y⌋): in LaTeX
  `\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}` (binary spacing on both
  sides; a shorter floor than a real `\lfloor`, raised so the stroke meets the middle of
  its stem at minus height), never `\bmod` or `\text{ mod }`; in markdown
  `[&LeftFloor;]{.hyphen}` (drawn by `.hyphen` in `asset/style.css`), not the word "mod",
  which is freed up for other uses. Code keeps its language's own `mod`/`%`.
- Parentheses: use them in equations and prose only where they are required. Extra
  parentheses imply that they are needed, which misleads when they aren't, so don't add
  or suggest them just for clarity. The usual precedence applies (3 + 5/4 = 4.25),
  and operators of the same priority apply left to right. The mod operator ranks with ×
  and ÷, so `x ⌊- 1 × 10` (eq-note)
  takes the mod first.
- Dec has no negative time zone offsets: the international date line and the prime meridian
  coincide, so a negative UTC offset becomes a positive Dec offset by adding 1 day. A
  holiday tied to a Gregorian dom or dow therefore lands 1 day later in the Americas.
  Christmas is 🝰299 in most of the world but 🝰300 in the Americas, and US Thanksgiving falls
  on 🝰267–🝰273, not 🝰266–🝰272. When checking such dates, apply the offset before calling
  them off by one. This mismatch comes from negative UTC offsets, not a weakness in Dec. Dec
  meets people where they are by adjusting dom/dow to their offset, so don't present it as
  a Dec drawback. The same applies to dates of sources from the Americas: Howard
  Hinnant (Vermont) dated his article 2021-09-01, so its Dec date is 2021+185 (not 184)
  while the tooltip still says September 1, 2021.
- Declef, the Dec music system (a later article), is built on 14.1275 Lq for C0 (Octave 0,
  Decioctave 0; octave `ꭓ`, decioctave `dꭓ`), as in eq-octa, eq-perb, and the code that uses them. It is deliberately
  not 440 Hz tuning (exact value 14.1278 Lq): Declef closely matches C and F♯ to Decioctaves
  0 and 5, the notes in between drift, and base24 gives exact standard piano notes when
  needed. Values derived from it (e.g. 3616.64 Lq for C8, 113.02 Lq) are correct; don't flag
  them as off from standard pitch.
- When a review comment argues about science (cosmology, astronomy, climate), base it on
  current evidence and on what the sentence actually claims, and say why.
- Before flagging a figure as outdated, read the text fragment in its link (`#:~:text=`):
  it often holds the current source value (the 2026 marathon record, 1:59:30 by Sabastian
  Sawe, is 83 m🝰).
- Review choices the user has settled, not to flag again: human-based units are "one size
  fits all" (a 4 z Vitruvian Man has a 1 z forearm though the cubit is 10/9 z); units that
  aren't essential to an article live only in the glossary (om, pent, °C); a symbol
  defined in the paragraph right after a table may appear in that table first;
  approximate ranges may round (A0 is 7.5 dꭓ, written 8); the dz³ list keeps its wine
  glass link.
- /dec opens with a short list of core units (🝰, b, o, z, v, e, and the prefixes deci to lili and
  deka to lakha); everything else is optional. There is no typable day symbol yet: x is rejected
  (X is 10 days, so x reads as a tenth of a day), as are t, j, d, ð, ﾾ, and д.
- Dechime labels are the auditory counterpart of Decolor labels (the same Dec notes; named after
  chiming clocks) and deserve equal recognition, though they are rarely used; /dec describes them in
  `#sec-cas`, with drivers as the example of eyes-busy use.
- dec/date conventions: the eoy is both a moment (the midnight after the last day) and the number
  365 or 366, equal to the syl, and an out-of-bounds 🝰oy refers to an adjacent year (2026+365 =
  2027+000). Countdown dates may be typed with a hyphen, but computers display a true minus
  (2027&minus;066), store the countup form (2026+299), and encode + as %2B in URLs. Positive and
  negative seasons overlap on purpose (S2 and S-1 share 35 or 34 days; @eq-season picks S-1); the
  pros and cons follow eq-season. Dec accents (ní, n̋i, mì) are optional and live in `#sec-acc`
  after the seasons, so tbl-vincommon shows only pi🝰, ni🝰, and mi🝰.
- When a request quotes broken markdown syntax verbatim (e.g. a link written as
  `"text" (url)` instead of `[text](url)`), fix the escaped/underlying issue in the source
  qmd rather than treating the quote as literal prose to preserve.

## Mixed-radix numerals (dec/time)

- Glyphs: digits 0–9 (radix 10), ☉☿♀♁♂♃♄♅♆ = 0–8 (b9), α–ω = 0–23 (b24, so β = 1,
  δ = 3, ζ = 5, η = 6, μ = 11, ν = 12). Every glyph fills one slot, whatever its radix.
- More glyph sets: Ogham letters = 0–24 (b25, Dec hours): zero-based from the Ogham space
  mark U+1680 (written `&#x1680;` in qmd) through ᚁ = 1 to ᚘ = 24, or one-based with
  ᚙ = 25 in place of 0. Counting rods 𝍠𝍮𝍯𝍰𝍱𝍭 = 0–5 (b6, tens of Dec minutes/seconds;
  the number of horizontal strokes is the value). Zodiac signs ♈︎…♓︎⛎︎ = 0–12 (b13, Woy
  ranks in dec/date), each followed by VS15 (U+FE0E) for text presentation.
- Dec hour minute second follows the same value rule: one b25, one b6, one b10, one b6,
  one b10 glyph (+ a b24 sid glyph): 1 🝮 = 1/25 🝰 = 40 m🝰, 1 ′ = 60 s = 1/1500 🝰,
  1 m🝰 = 90 s.
- Value rule (applies everywhere): reading left to right, a glyph's place value is the
  place value of the glyph to its left divided by its own radix; the first slot after the
  point divides 1 🝰. So β in the first slot = 1/24 🝰, and 0000☿ = 1/9 a🝰 = 1 Dec s.
- Ticking to🝰 (a live clock) uses the fixed sequence 10, 10, 10, 9, 10, 24: d🝰, c🝰, m🝰, a
  b9 digit (tens of Dec s), a Dec-second digit, and a sid digit (1/24 Dec s). Durations,
  offsets, and static to🝰 may put b9, b10, or b24 glyphs in any slot; the fixed sequence
  is one case of the same value rule. In these, β d🝰 (1 𐆒), β00 m🝰, and similar are fine.
- Units: a numeral is in the unit of its last glyph's slot, and dots are optional (the user
  prefers none). Slots step by 10: 1 d🝰, 2 c🝰, 3 m🝰, 4 a🝰 (alpi), 5 l🝰 (liliday, or beat b),
  6 h🝰. An offset starts in the d🝰 slot, so its glyph count sets its unit, and leading
  zeros matter: to🝰−δ = to🝰−125 (3 𐆒); a 1-bem offset is to🝰−000♄η (5 glyphs, l🝰).
  The kind of glyph shows the radix, so a 🝰oy plus a tom needs only one dot:
  227.375♀7 = 227.37530. This convention is intentional; don't push back on it.
- Examples: 1 𐆒 = β d🝰 = 41♄ a🝰 = 41.♄ m🝰; 3 𐆒 = δ d🝰 = 125 m🝰; 1 bem = ♄η l🝰
  (as a fixed to🝰: 000♄2ν); 1 Dec s = ☿ l🝰; 1 SI s = ☿β h🝰.
- Shortcut: a glyph right after a decimal digit is worth glyph × 10 / radix of its slot's
  unit (19υ ds = 190 + 19 ÷ 2.4 = 19 SI s; 41♄ a🝰 = 410 + 6 × 10/9). After another
  non-decimal glyph, use the value rule instead: ♄η l🝰 = 6/9 + 6/216 m🝰, not
  66.67 + 2.5 l🝰. Check with nonzero letters, since α and ☉ hide errors.
- After the first non-decimal glyph, digits don't convert one for one: β00 m🝰 = 41.67 m🝰,
  and 375♀7 = 37530 l🝰 only because 27 Dec s = 30 beats (375♀8 = 37531.1 l🝰). A numeral
  that contains a letter isn't a whole number of its unit.
- sid digit = (s − sis) × 24 mod 24 = sis mod 24 (round down for a fraction of an SI
  second). s = sis / 0.96 = ds / 10, and sis = 0.96 s = 0.096 ds.
- Offsets are submultiples of a day: 0 ≤ offset < 1 🝰. An offset starts in
  the d🝰 slot, so by the value rule every glyph is a fraction of 1 🝰, and
  even all-maximal glyphs (ω♆…, 99…) only approach 1 🝰. Whole-day shifts go
  in the 🝰oy, never the offset (hence no negative offsets: UTC−5 → +19 🝮).
- To convert an offset to days, divide its value in its unit by 10^L, where
  L is its glyph count. Read δ / 10 as δ d🝰 (= 1.25 d🝰) ÷ 10 = 0.125 🝰, not
  as the glyph's face value 3 ÷ 10. So δ d🝰 = 3/24 🝰 = 125 m🝰: δ / 10 =
  125 / 1000. This is the only consistent reading; don't flag it as
  ambiguous or wrong.
