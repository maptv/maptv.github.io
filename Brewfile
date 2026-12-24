# System tools for building maptv.github.io on macOS. See DEPENDENCIES.md.
# Install with: brew bundle --file=Brewfile
# Python 3.16 isn't here: it isn't in Homebrew yet (see DEPENDENCIES.md).

cask "quarto"         # renders and publishes the site
cask "r-app"          # R (CRAN build): knitr engine for dec, dec/date, dec/time
brew "julia"          # Julia cells in the knitr pages (run through JuliaCall)
brew "bash"           # the shell every build command uses
brew "weasyprint"     # PDF engine for cv/index.qmd
cask "google-chrome"  # headless Chrome draws `mermaid-format: svg` diagrams

# Optional: only for dec/date/convert.sh and its Jupyter kernels
brew "deno"           # TypeScript notebooks (`deno jupyter --install`)
brew "lua"            # Lua notebooks (kernel xlua comes from conda-forge xeus-lua)

# Optional: repo tooling
brew "gh"             # GitHub CLI (PRs, Actions)
brew "node"           # npm ci for package.json (Copilot language server only)
