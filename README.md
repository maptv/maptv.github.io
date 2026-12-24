# maptv.github.io

Source of [maptv.github.io](https://maptv.github.io), a [Quarto](https://quarto.org)
website. A push to `main` publishes it through `.github/workflows/gh-pages.yml`.

## Requirements for building the site locally

Publishing alone needs only Quarto. `_quarto.yml` sets `freeze: true`, so a project
render reuses the output stored in `_freeze` instead of running the code again. The
code runs only when a page is rendered on its own or its freeze is cleared, and that
needs more:

- **Quarto** renders, previews, and publishes the site.
- **bash** runs every build command. Don't use zsh, whose interactive setup can get
  in the way.
- **R** with **knitr** and **rmarkdown** runs the knitr pages: dec, dec/date, and
  dec/time.
- **reticulate** (R) runs the Python cells in those pages with **Python 3.16**.
  Python 3.16 is required because the dec/time code uses `math.sinpi` and
  `math.cospi`, which older versions lack. These cells use only the standard library.
- **JuliaCall** (R) runs the Julia cells in those pages with **Julia**. They use only
  the Dates standard library.
- **Jupyter** and **jupyter-cache**, in the Python that Quarto finds, read the
  embedded `.ipynb` notebooks, render ml/prob (with pandas, seaborn, scikit-learn,
  and matplotlib), and support `cache: true`.
- **WeasyPrint** turns `cv/index.qmd` into a PDF.
- **Chrome** draws the mermaid diagrams that use `mermaid-format: svg`.

These are listed in three files: `Brewfile` (system tools), `DESCRIPTION` (R
packages), and `requirements.txt` (Python packages). `DEPENDENCIES.md` has a table
of all of them.

Optional extras:

- `dec/date/convert.sh`, which regenerates the per-language notebooks, needs jupytext
  and the Jupyter kernels IRkernel, IJulia, bash_kernel, xeus-lua (kernel `xlua`),
  and Deno.
- The font scripts in `.github/scripts/`, which rebuild the fonts in `asset/`, need
  fonttools and brotli plus the source fonts named at the top of each script.

Not needed: a separate pandoc (Quarto bundles one), LaTeX (the PDF uses WeasyPrint),
and npm packages for the OJS cells (they load from a CDN). `package.json` holds only
the Copilot language server.

## Installation and setup

Run these from the repository folder in bash, in order.

### 1. System tools

Install Quarto, R, Julia, bash, WeasyPrint, Chrome, and the optional tools:

```bash
brew bundle --file=Brewfile
```

### 2. Python 3.16

Homebrew has no `python@3.16` yet. Download the macOS installer from
<https://www.python.org/downloads/> (pre-releases included) and run it. It puts
`python3` in `/usr/local/bin`. Check it:

```bash
/usr/local/bin/python3 --version
```

The first `python3` on `PATH` may be another version (e.g. miniforge's), so always
use the full path when checking.

### 3. R packages

Install knitr, rmarkdown, reticulate, and JuliaCall from `DESCRIPTION`:

```bash
Rscript -e 'install.packages("pak", repos = "https://cloud.r-project.org"); pak::local_install_deps()'
```

Add `dependencies = TRUE` to `local_install_deps()` to include IRkernel too.

### 4. Julia side of JuliaCall

This installs RCall and Suppressor into Julia and takes a few minutes:

```bash
Rscript -e 'JuliaCall::julia_setup()'
```

### 5. Python packages

Install Jupyter and the rest of `requirements.txt` into the Python that Quarto uses
(`quarto check` shows which; set `QUARTO_PYTHON` to choose another):

```bash
python3 -m pip install -r requirements.txt
```

### 6. Point reticulate at Python 3.16

The knitr Python cells need this variable in the same bash command that renders. Add
it to `~/.bashrc` or export it before rendering:

```bash
export RETICULATE_PYTHON=/usr/local/bin/python3
```

### 7. Check

```bash
quarto check
RETICULATE_PYTHON=/usr/local/bin/python3 Rscript -e 'reticulate::py_config()'
```

`quarto check` should find R with knitr and rmarkdown, and Python with Jupyter.
`py_config()` should report `/usr/local/bin/python3` at version 3.16.

## Building

```bash
quarto preview --port 4200   # live preview that re-renders on save
quarto render                # full render into _site, reusing _freeze
```

Rendering one knitr page on its own (e.g. `quarto render dec/time/index.qmd`) reruns
its code and rewrites its `_freeze` output, which then has to be committed.
