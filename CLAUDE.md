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
  `quarto preview` is already running (port 4200) and re-renders on save,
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
  it never takes an "s", prefixed or not: "2 kilozem" means 2 thousand zone equatorial
  meters. Taur (𝜏r) and omegar (ωr) are readings of formulas, so they are invariable too:
  "2 kilotaur" is 2000𝜏r, never "kilotaurs" or "milliomegars". Transliterated foreign
  words are also invariable: jīng, wěi, and xún never take an "s". The short names of turn
  multiples and submultiples are like abbreviations, so they are invariable too: dek, hect,
  kilo, meg, dime, cent, mil, sec, mic, nan, and the rest ("4 cent", never "cents"; hect is
  short for hectoday or hectodays). Naturalized English words with Latin or Greek roots
  (turn, beat, line, perbeat, degree) pluralize normally.
- Acronym case: acronyms Dec coins are all lowercase (doy, tod, tzo); external acronyms
  keep their standard form (UTC, HSL, HSV, RGB, ISO, JDN, BMI). This applies to link text
  and tooltips, not to anchors like `#utc`. Case can tell them apart: Dec's bpm (beats
  per milliday) vs. the external BPM (beats per bem). Beats per minute (the Dec minute)
  are bp′ (with a prime). Don't use ‰ as a symbol: once per milliday is `Hq`.
- Minus vs. negative: in prose, the binary minus is `&minus;` (as wide as a plus sign in
  every font) and the unary negative sign is a plain hyphen (`-365`), matching
  `\text{x} - \text{y}` vs. `\text{-y}` in LaTeX. Don't use `[-]{.mono}`.
- Retired names: longitude is in wěi (`w`, `dw`, `mw`), not parallels/λ; latitude is in
  jīng (`j`, `dj`, `mj`), not meridians (`m`, `mm`) or φ, but geographic terms like "prime
  meridian" and "quarter meridian" stay; "parallel" is fine for explaining what a wěi is,
  and parallels are "circles of latitude", never "lines of latitude"; "lines of longitude"
  is fine for the ten half-circle lines that separate the Dec time zones (ten full circles
  would make only five lines), so don't swap it for "meridian", which can mean a half or a
  full circle; days in the year is `syl`, not `n` (`n` is the nanoturn); the inverse of a beat is
  perbeat (`p`, formerly `þ`), not `iob`; the 400-year period
  is a quadricentennial (`Qoe`, `yoQ`, `doQ`), not a cycle (`coe`, `yoc`, `doc`), because
  Hinnant calls it an era; the 467-day Decyther period is a hexadecimester (`doh♀`, `q♀oh♀`,
  `🝱oh♀`, `boh`), not a cycle. Every Venusian period acronym is written with a ♀ subscript
  (`doh~♀~`, `doq~♀~`, `boq~♀~`, `q~♀~oh~♀~`); those that clash with an Earth one link to a
  `…venus` glossary id (`#dohvenus`). The era stays open-ended (`doe`, `yoe`, `boe` count from
  the Dec epoch and never restart); 10000 years is a decamillennium, `ↂy`, and the digits of
  a year number are ↂKHXy (decamillennium, millennium `Ky`, century `Hy`, decade `Xy`, year).
- Calendar periods: a day (`🝰`, the alchemical day-night U+1F770; never `d`, which is the deciday
  (the unstroked đ, inverse of the quotidecidie `q`) and the deci prefix in `dj`, `dw`; likewise `c` is the
  centiday and `m` the milliday, so the tod digits are dcmlb, the unstroked đȼ₥łƀ) and a year (`y`) are each one turn of the Earth (a spin and
  an orbit), so they stay lowercase. Groups of days or years are uppercase or symbols:
  pentaday `⬠`, week `W`, dek `X`, month `🝱` (the alchemical symbol for month, U+1F771,
  because months are 28 to 31 🝰), bimester `B`, hect `H`, tricennium `ﾵ` (halfwidth Hangul
  sios, U+FFB5; 30 lunar years), quadricentennial `Q`. Acronyms follow: `doW`, `boW`, `Woy`,
  `Wo🝱`, `do🝱`, `bo🝱`, `🝱oy`, `y🝱d`, `doB`, `boB`, `soB`, `PoB`, `doQ`, `yoQ`, `Qoe`,
  `doﾵ`, `yoﾵ`; "DoW 0", "Do🝱 1", "DoB 0" at the start of a phrase (`🝱oy` and `Woy` start
  the same way). Anchors, equation and section ids, OJS identifiers, and code keep the old
  lowercase names (`#dow`, `#eq-moy`, `#sec-dom`, `dob` in code). "days in month" is
  `di🝱` (a tooltip, not a glossary entry).
- Dek and hect (formerly xún and bǎi) are the decaturn `Ӿ` and hectoturn `Ħ`. Without the
  stroke they are the day-specific symbols: a dek of days (decaday, spelled with a c) is `X`
  in `X`, `doX`, `piX`, `niX`, `miX`, `Xir`, `PoX` ("DoX 3" at the start of a phrase), and a
  hect of days (hectoday) is `H` in `H`, `doH`, `piH`, `niH` (formerly `x` and `ﾲ`). Case keeps
  them apart from the hour `h` and from Venusian `doh~♀~`. Prose says "day of dek", never "day
  of xún". Anchors keep the old names (`#x`, `#dox`, `#pix`, `#xun`, `#dayofxun`, `#baekil`,
  `#pibaekil`, `#nibaekil`, `#dobaekil`); xún, bǎi, and baek stay in the glossary only as
  mnemonics. OJS identifiers (`decDoxGrave`) and CSS classes (`.doxdiagram`) keep their names.
  `h` is the Dec hour (1/25 🝰) and the prime `′` the Dec minute (1/1500 🝰; anchor `#m`), never `m`,
  which is left to the milliday `m` and the milli prefix (`mw`, `mj`);
  the 24-per-day hour, minute, and second are `heh` (Hipparchian equinoctial hour), `bem`
  (Birunian equinoctial minute), and `sis` (SI second, 1/86400 🝰); `s` (or sec) is the Dec
  second (1/90000 🝰). Don't use `bes`, and don't distinguish seconds with and without leap
  seconds: Dec handles leap seconds with offsets. `hms`, `hod`, `moh` still mean the
  conventional triplet.
- Symbols: the turn is lowercase `t` (`[t](#t)`, anchor `#t`). Its
  inverse, the inverse turn, is the Yi syllable `ꊰ` (with `.big`) or the letter `f`, both
  linked to `#f`; `[ꓕ]{.invt}` (a flipped t) is retired, though `.invt` stays in
  `asset/style.css`. The orthodrome
  meter (om, a decazem, 10 z = 4 sim) is `ॐ` (with `.mono`, `#om`; `ø` is retired), and the stroked `ॐ̵`
  (ॐ + U+0335, from the FreeMono-om subset, whose bar `.github/scripts/stroke_om_font.py` draws) is
  the general om, 1e-7 t, like `z` and `ƶ`. The octave is `x` (`#chroma`: it multiplies a
  frequency by 2 and is like chi, for chroma) and the decioctave `dx` (`#do`), never `o`. The FreeMono
  subset family `FreeMonoSym` has the pentagon `⬠` (U+2B20, from FreeMono Bold for thicker
  strokes). The pent (5 t) is `⬠̸` (⬠ + U+0338, `#pt`), and a pentaday is ⬠, never p, but
  its acronyms use the letter P instead, like doy (not do🝰): PoX, PoB, Pir, doP ("DoP 0" at the start
  of a phrase; ids stay `#p`, `#pox`, `#pob`, `#pir`, `#dop`). The sim comes from a quarter orthodrome, the zem from a tenth of one. - Stroked turn symbols: a stroke (like the crossbar of t) marks a general turn. Multiples:
  pent `⬠̸`, dek `Ӿ`, hect `Ħ`, kilo `Ꝁ`, myriad `ↂ̵` (the Roman numeral ↂ, U+2182, + U+0335),
  lakh `Ł`, meg `M̸`, crore `Ȼ`, octad `Ø`, gig `Ǥ`, ter `Ŧ`, pet `Ᵽ`, exa `Ɇ`, zet `Ƶ`, yotta `Ɏ`,
  rot `Ɍ`, quet `Ꝗ`. Submultiples: dime `đ`, hour `🝮` (1/24 t, the alchemical hour U+1F76E,
  unstroked, in `tbl-sub` and the glossary `#heh` entry only; prose keeps heh), hour `ħ` (1/25 t), cent `ȼ`,
  mil `₥` (never "mill" or `mt`), min `′̵` (prime + U+0335, 1/1500 t; a plain prime ′ is a minute of time or of a
  coordinate), line `ł`, sec `ꟍ` (1/90000 t, not a stroked double prime), beat `ƀ`, mic `µ̸`, om `ॐ̵`,
  zem `ƶ`, nan `ꞥ`, pic `ᵽ`, femt `ꞙ`, att `ⱥ`, zept `z̸`, yoct `ɏ`, ront `ɍ`, quect `ꝗ`;
  perbeat `ꝑ`. Multiples are uppercase and submultiples lowercase, with or without the stroke.
  Digits of a turn number: ǤØȻM̸Łↂ̵ꝀĦӾt.đȼ₥łƀµ̸ॐ̵ƶꞥ (ħ and ′̵ are not digits). Ids: `#dt`, `#ct`, `#mt`, `#l`,
  `#s`, `#b`, `#mic`, `#om`, `#z`, `#n`, `#k`, `#myr`, `#L`, `#M`, `#C`, `#O`, `#G`, `#T`,
  `#dek`, `#hect`, `#pt`; the large and
  small prefixes beyond these are listed only in the glossary, not in `tbl-mul`/`tbl-sub`.
  Stroked symbols stand alone and appear from Tables 2 and 3 of /dec onward; with a prefix
  the letters are plain (dm🝰, µ🝰, Kz, mo, Kg). Plain letters are for specific units: `b`
  is a centimilliday (or centimilliwěi or centimillijīng), `ƀ` a centimilliturn; `s` a
  second of a day, `z` a zem of length, `l` a line of a day. Beats and perbeats compared as
  period and frequency are `b` and `p`. The stroke may be dropped when the bare letter is
  the same unit applied to days or is not a Dec unit, never when it is an unrelated Dec
  unit (ƀ→b, Ħ→H, Ӿ→X, ⬠̸→⬠, ↂ̵→ↂ, Ł→L, M̸→M, Ȼ→C, Ø→O, Ŧ→T, đ→d, ₥→m, ȼ→c, ॐ̵→ॐ are fine; ᵽ→p, ꞙ→f, ⱥ→a, ɍ→r,
  z̸→z, ɏ→y, ꝗ→q are not). Mic is the micro sign plus U+0338, never Greek μ + U+0338.
  Fonts: `DecTurn` and `DecTurnMono` in `asset/style.css` (DejaVu Sans subsets; ꟍ and ꞙ
  are drawn by `.github/scripts/build_turn_fonts.py`, which rebuilds both) cover the letters Verdana and
  Menlo lack, plus ↂ and Ȼ, and the short stroke overlay U+0335, centered on ↂ so that ↂ̵
  comes from one font (in `.mono`, one cell wide). `.github/scripts/build_symbol_fonts.py` builds the ﾵ
  subset (Baekil family, like ﾲ) and the `Alchemy` subset (🝱, Noto Sans Symbols). The
  subsets still hold ℥, ℨ, ℈, 🝲, and 🝳 from a retired apothecary set; they are unused. `m` alone is the milliday, so it is never the meter: an SI unit is
  `si` followed by its usual SI symbol, prefix included: `sim`, `sikm`, `sidm`, `sicm`,
  `sim²`, `sidm²`, `sicm³`, `sikm/h` (kilometers per Dec hour), `sig`, `sikg`, `simg`,
  `sil`, `siml`, `sis`. Glossary ids follow the symbol (`#sikm`, `#sicm3`, `#sikg`). The micro prefix is the micro sign `µ` (U+00B5, `&micro;`);
  the Greek letter `μ` (U+03BC) is reserved for the base24 digit 11.
- Prefixes: Dec doesn't use every metric prefix or use them exactly as SI does. `Ꝁ` (or `K`) is
  kilo (a thousand turns), never keg (the keg is z³). Multiple prefixes are uppercase like
  the multiples themselves: kilo `K` (`Kz`, `Ko`, `Kg`, `Kv`, `Kz²`, `Kωr`), hecto `H`
  (hectoquotidecidie `Hq`, anchor `#hq`; hectozem `Hz`, which is not hertz: Dec uses perbeats), deca `X` (decasecond `Xs`, square
  decazem `Xz²`), never `k`, `ﾲ`, or `D`. Anchors keep the old names (`#kz`, `#kg`, `#bzem`,
  `#decasec`, `#Dz2`). SI units keep SI case after `si` (`sikg`, `sikm`), and a column of
  plain SI units in a comparison table (`_kegtable.qmd`) stays SI. Ter is `Ŧ` (`#T`; lowercase `t` is the turn, and the tricennium is `ﾵ`). The binary
  prefixes kibi `㎅̵`, mebi `㎆̵`, gibi `㎇̵` (`#kib`, `#mib`, `#gib`; stroked with U+0335 like ↂ̵) come from the Baekil
  font subset in `asset/style.css`, whose U+0335 bar `.github/scripts/stroke_binary_font.py` draws; there is no TB character, so no binary prefix comes after ter. Plain letters that SI uses for small prefixes keep their Dec
  meanings: `f` inverse turn, `a` arcbeat, `z` zem, `y` year, `r` rose, `q` quotidecidie (10 per day, 1/d; hectoquotidecidie `Hq` = 100 q, once per m; `p` = 100 Hq);
  femto, atto, zepto, yocto, ronto, quecto are only the stroked `ꞙ ⱥ z̸ ɏ ɍ ꝗ`. `n` is the nanoturn. `p` alone is the
  perbeat (the pent is `⬠`); a picotaur (po) is a decimillizem (dmz, 10^-4 z).
- Mass and volume: `g` is both the grain (granum) and the drop (gutta), and almost every
  Dec unit measures both mass and volume (the weight or volume of that much water). Only
  the pound (8000 g of mass) and the pint (8000 g of volume) split them. The quart (16000 g)
  is also the kebigram and the kilotad; like grain and drop, these are synonyms. Ladder:
  smidgen 2, pinch 4, dash 8, tad 16, barspoon 32, teaspoon 64 (each half the next), then
  tablespoon 250, ounce `u` 500 (`#u`; never `℥`), egg `e` 1000 (dz³), cup 4000, pound or
  pint 8000, quart 16000, gallon 64000, keg 10^6 (z³, Mg), ton 16×10^6 g. There is no tun,
  wine glass, dram, or scruple. /dec shows them in one 3-column table (`_massvolumetable.qmd`,
  `#tbl-massvolume`, 20 rows in grain, egg, and keg groups): the first column gives the fold
  change against the US unit it names (US mass values for the grain, ounce, egg, pound, and
  ton; US volume values otherwise). From the quart down the table, counts are written as
  powers of ten (`16 &times; 10^3^`, `1.024 &times; 10^6^`).
- Partly collapsed tables: `asset/collapse.js` (with CSS in `asset/style.css`) hides rows
  whose first cell has `.more` in a table div with `.collapsible`, behind a "Show all"
  button; a table partial loads it with a raw-HTML `<script>`. No table uses it now: the
  user prefers full tables (about 20 rows) where the full list shows a pattern.
- Audience: Dec articles are written for Dec users. Dec replaces much of the metric
  system and openly redefines units, so don't cater to readers of other systems or teach
  them the system they already use (no conversion cheat sheets). Redefined units take
  their plain names without "Dec": mile, inch, pound, ounce, grain, hour, minute,
  second, and so on (1 mph, a mile per hour, = 1 mv). The conventional time units are
  heh, bem, and sis. Only when a non-Dec unit must be named, call it US customary, e.g.
  US customary mile (ucm).
- Clashes with other systems are intentional, not problems to flag: `Kg` is the kilograin
  (64 g), which Dec uses instead of the kilogram (a kilogram-sized unit is the kebigram,
  16 kilograins, also called a quart or kilotad); `o` is the taur (𝜏r, short for orthodrome, a full circle; anchor `#c`; never `c`),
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
  a Dec drawback.
- Declef, the Dec music system (a later article), is built on 14.1275 p for C0 (Octave 0,
  Decioctave 0; octave `x`, decioctave `dx`), as in eq-octa, eq-perb, and the code that uses them. It is deliberately
  not 440 Hz tuning (exact value 14.1278 p): Declef closely matches C and F♯ to Decioctaves
  0 and 5, the notes in between drift, and base24 gives exact standard piano notes when
  needed. Values derived from it (e.g. 3616.64 p for C8, 113.02 p) are correct; don't flag
  them as off from standard pitch.
- When a review comment argues about science (cosmology, astronomy, climate), base it on
  current evidence and on what the sentence actually claims, and say why.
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
  one b10 glyph (+ a b24 sid glyph): 1 h = 1/25 🝰 = 40 m, 1 ′ = 60 s = 1/1500 🝰,
  1 m = 90 s.
- Value rule (applies everywhere): reading left to right, a glyph's place value is the
  place value of the glyph to its left divided by its own radix; the first slot after the
  point divides 1 🝰. So β in the first slot = 1/24 🝰, and 0000☿ = 1/9 dm🝰 = 1 Dec s.
- Ticking tod (a live clock) uses the fixed sequence 10, 10, 10, 9, 10, 24: d, c, m, a
  b9 digit (tens of Dec s), a Dec-second digit, and a sid digit (1/24 Dec s). Durations,
  offsets, and static tod may put b9, b10, or b24 glyphs in any slot; the fixed sequence
  is one case of the same value rule. In these, β d (1 heh), β00 m, and similar are fine.
- Units: a numeral is in the unit of its last glyph's slot, and dots are optional (the user
  prefers none). Slots step by 10: 1 d, 2 c, 3 m, 4 decimilliday (dm🝰), 5 cm🝰 = beat,
  6 µ🝰. An offset starts in the d slot, so its glyph count sets its unit, and leading
  zeros matter: tod−δ = tod−125 (3 heh); a 1-bem offset is tod−000♄η (5 glyphs, cm🝰).
  The kind of glyph shows the radix, so a doy plus a tom needs only one dot:
  227.375♀7 = 227.37530. This convention is intentional; don't push back on it.
- Examples: 1 heh = β d = 41♄ dm🝰 = 41.♄ m; 3 heh = δ d = 125 m; 1 bem = ♄η cm🝰
  (as a fixed tod: 000♄2ν); 1 Dec s = ☿ cm🝰; 1 SI s = ☿β µ🝰.
- Shortcut: a glyph right after a decimal digit is worth glyph × 10 / radix of its slot's
  unit (19υ ds = 190 + 19 ÷ 2.4 = 19 SI s; 41♄ dm🝰 = 410 + 6 × 10/9). After another
  non-decimal glyph, use the value rule instead: ♄η cm🝰 = 6/9 + 6/216 m, not
  66.67 + 2.5 cm🝰. Check with nonzero letters, since α and ☉ hide errors.
- After the first non-decimal glyph, digits don't convert one for one: β00 m = 41.67 m,
  and 375♀7 = 37530 cm🝰 only because 27 Dec s = 30 beats (375♀8 = 37531.1 cm🝰). A numeral
  that contains a letter isn't a whole number of its unit.
- sid digit = (s − sis) × 24 mod 24 = sis mod 24 (round down for a fraction of an SI
  second). s = sis / 0.96 = ds / 10, and sis = 0.96 s = 0.096 ds.
- Offsets are submultiples of a day: 0 ≤ offset < 1 🝰. An offset starts in
  the d slot, so by the value rule every glyph is a fraction of 1 🝰, and
  even all-maximal glyphs (ω♆…, 99…) only approach 1 🝰. Whole-day shifts go
  in the doy, never the offset (hence no negative offsets: UTC−5 → +19 h).
- To convert an offset to days, divide its value in its unit by 10^L, where
  L is its glyph count. Read δ / 10 as δ d (= 1.25 d) ÷ 10 = 0.125 🝰, not
  as the glyph's face value 3 ÷ 10. So δ d = 3/24 🝰 = 125 m: δ / 10 =
  125 / 1000. This is the only consistent reading; don't flag it as
  ambiguous or wrong.
