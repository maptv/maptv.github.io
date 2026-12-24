# Dependencies

What it takes to render and publish this site on a fresh Mac. Publishing alone
needs only Quarto, because `freeze: true` reuses the output in `_freeze`; the rest
is needed to rerun the code (a page rendered on its own, or a cleared freeze).

| What | Version | Used for | Install |
|---|---|---|---|
| Quarto | 1.11+ | render, preview, publish | `Brewfile` |
| bash | latest | every build command (not zsh) | `Brewfile` |
| R | 4.x | knitr engine: dec, dec/date, dec/time | `Brewfile` (r-app) |
| R: knitr, rmarkdown | | knitr engine | `DESCRIPTION` |
| R: reticulate | | Python cells in knitr pages | `DESCRIPTION` |
| R: JuliaCall | | Julia cells in knitr pages | `DESCRIPTION` |
| Python 3.16 | 3.16 | knitr Python cells (`math.sinpi`, `math.cospi`) | python.org installer |
| Julia | 1.10+ | knitr Julia cells (only the Dates stdlib) | `Brewfile` |
| Jupyter Python | 3.x | embedded `.ipynb`, ml/prob, `cache: true` | `requirements.txt` |
| WeasyPrint | | `cv/index.qmd` to PDF | `Brewfile` |
| Chrome | | `mermaid-format: svg` diagrams | `Brewfile` |

Optional, only to regenerate notebooks with `dec/date/convert.sh`: jupytext
(`requirements.txt`), IRkernel (`DESCRIPTION` Suggests), IJulia, bash_kernel,
xeus-lua (kernel `xlua`), and Deno (`deno jupyter --install`). Optional, only to
rebuild the fonts in `asset/`: fonttools and brotli (`requirements.txt`) plus the
source fonts named at the top of each script in `.github/scripts/`.

Not needed: a separate pandoc (Quarto bundles one), TinyTeX or LaTeX (the PDF
uses WeasyPrint), and npm packages for OJS cells (they load from a CDN at view
time). `package.json` holds only the Copilot language server.

## Setup

See the installation and setup steps in `README.md`.

## Where else these are listed

- `.github/workflows/gh-pages.yml`: CI needs only Quarto, Jupyter, and WeasyPrint,
  since it publishes from `_freeze`.
- `.devcontainer/`: Codespaces builds Python 3.16 from source, installs R with
  knitr, rmarkdown, and reticulate, and runs `npm ci`. It has no Julia.
- `~/maptv/setup` (separate repo): the machine setup script and its Brewfile.
