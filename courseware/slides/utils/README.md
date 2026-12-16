# Slide Toolchain

Containerized pipeline that turns the Markdown slide deck in [`../md`](../md)
into PowerPoint and PDF using [Marp](https://marp.app/). Everything runs inside a
small Linux container, so the exact same toolchain works on macOS, Windows, and
Linux with no local installs beyond a container engine.

```
md/*.md  ──preprocess.mjs──►  Marp Markdown  ──marp──►  pptx/*.pptx + pdf/*.pdf
```

The decks are authored in a clean, tool-agnostic convention (YAML front matter,
`#`/`##` headings, no `---` rules; see below). At build time `preprocess.mjs`
converts each deck into Marp-ready Markdown, and Marp renders it with the
[`courseware.css`](courseware.css) theme. Authors never write Marp scaffolding by
hand.

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/), installed and
  **running**: start it and wait for "Engine running" before converting. (On
  Linux, Docker Engine works too.) The scripts check for both and tell you which
  is missing.
- Nothing else: Node, Marp, and a headless Chrome live inside the image.

## Usage

From this `utils/` folder:

**macOS / Linux**

```bash
./convert.sh              # build the image (first run) + convert all decks
./convert.sh --no-build   # skip the build; re-convert only
```

**Windows (PowerShell 7+)**

```powershell
.\convert.ps1             # build the image (first run) + convert all decks
.\convert.ps1 -NoBuild    # skip the build; re-convert only
```

Outputs land in [`../pptx`](../pptx) and [`../pdf`](../pdf). The course has one deck,
`../md/GitHub-Fundamentals-and-Copilot-Slides.md`, so the class zip ships one slide PDF,
`../pdf/GitHub-Fundamentals-and-Copilot-Slides.pdf`. A pptx or pdf whose deck is gone is removed.

The container copies `entrypoint.sh` and `preprocess.mjs` when the image is built, so after
changing either one, convert without `--no-build` / `-NoBuild`.

> The `.pptx` files are **image-based** (each slide is rendered as a picture).
> That is expected: the generated decks are for projecting, not hand-editing.
> The PDF is the primary deliverable.

## Files

| File | Role |
|------|------|
| `Dockerfile` | Defines the image: the official Marp CLI image + fonts. |
| `entrypoint.sh` | Runs **inside** the container: preprocess → Marp (pptx + pdf) → remove outputs without a deck. |
| `preprocess.mjs` | Converts an authored deck into Marp-ready Markdown (front matter, slide breaks, section/title classes, absolute diagram paths). |
| `courseware.css` | The Marp theme: professional look + bordered code/terminal blocks. |
| `convert.sh` | Host wrapper for macOS/Linux: builds the image and runs the container. |
| `convert.ps1` | Host wrapper for Windows. |
| `.gitattributes` | Forces LF endings so the container scripts run under Linux. |

## Editing the deck

1. Edit [`../md/GitHub-Fundamentals-and-Copilot-Slides.md`](../md/GitHub-Fundamentals-and-Copilot-Slides.md): a short
   welcome section, then one `#` divider per module. It holds at most 75 content (`##`) slides and
   none on setup; the validations check both.
2. Re-run `./convert.sh` (or `.\convert.ps1`).
3. Run the validations from the repository root. `test_generated.py` compares each slide with its
   PDF page and names any page whose words differ: a clipped slide (shorten it, or split it if the
   slide budget allows, and convert again) or a deck that wasn't converted.

   ```powershell
   uv run --project courseware/validations pytest courseware/validations/test_generated.py
   ```

### Slide Markdown conventions

Decks are authored in a plain, readable convention that `preprocess.mjs` maps to Marp:

- A YAML block at the top (`title`, `subtitle`, `author`) becomes the **title slide**.
- `#` headings are **section-divider** slides (title only, rendered on a dark background).
- `##` headings start a **content** slide; bullets/code/tables under it are the body.
- **No `---` rules**: headings drive the slide breaks. The
  preprocessor inserts the Marp `---` separators for you and is fence-aware, so a
  `#` comment *inside* a ```` ``` ```` code block is never mistaken for a heading.
- **Diagrams only, one per slide.** The only images are course diagrams from
  [`../../diagrams/png`](../../diagrams/png), each on its own `##` slide:

  ```markdown
  ## Chat agents and permissions

  ![w:1000](../../diagrams/png/01-chat-agents-and-permissions.png)
  ```

  `preprocess.mjs` rewrites the relative path to an absolute one, `convert.*`
  mounts `courseware/diagrams` read-only at `/diagrams`, and `entrypoint.sh` passes
  `--allow-local-files` so Marp can load it. The theme scales every image to fit
  under the slide title (keeping its aspect ratio), so it is never clipped.

Keep bullets terse and code blocks reasonably short. The theme comfortably fits
~9 bullets or a ~16-line code block per slide; if a slide would overflow, split it
into two `##` slides. (Marp does not shrink content to fit, so content that exceeds
the slide is clipped.)

## Theming

The look is controlled entirely by [`courseware.css`](courseware.css), read from
this folder at build time (no image rebuild needed to tweak it; re-run
`convert`). Highlights:

- Dark title and section-divider slides; light content slides with an accent
  underline under each heading and a course-name footer + slide number.
- **Code blocks** render as bordered boxes in a smaller monospace font. Shell /
  terminal fences (```` ```bash ````, `sh`, `console`, `powershell`, …) render on
  a dark "terminal" background; other languages render light.
- **Syntax colours** are set per surface (`--tok-*` variables): every token colour
  is at least 6:1 against its block's background, light or dark. Check a new
  colour's contrast before using it; the default theme's colours are unreadable on
  the dark blocks.
- Fira Code **ligatures are disabled** so JavaScript operators (`=>`, `===`,
  `!==`, `??`) render exactly as typed, which matters in a teaching deck.

To change fonts or colors, edit the CSS variables at the top of the file.

## Troubleshooting

- **`docker` not found:** install Docker Desktop, then open a new terminal so
  `docker` is on your PATH.
- **"Docker is installed but not running":** start Docker Desktop and wait until
  it reports the engine is running, then re-run.
- **Permission denied on the volume (SELinux Linux hosts):** add `:Z` to the
  volume mounts in `convert.sh` (`-v "$SLIDES_DIR":/work:Z`, and the same for
  the diagrams volume).
- **A diagram slide is blank:** check the image path resolves from `md/` to
  `../../diagrams/png/<name>.png` and that the PNG exists (re-render it from its
  SVG with the diagram-builder tool).
- **A code slide is clipped at the bottom:** the slide has too much content;
  split it into two `##` slides (Marp does not auto-shrink).
- **Fonts look off in the PDF:** add more font packages to the `Dockerfile`
  (e.g. `fonts-noto`) and rebuild.
