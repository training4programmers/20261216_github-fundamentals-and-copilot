"""Gates: relative links and images resolve (in the class zip too, whose course pages are HTML), every
diagram exists in all three formats, the prose follows the house style (no em dashes anywhere, no
emoji in decks), nothing a student or an instructor uses needs uv, and no file names the client."""

import hashlib
import html
import json
import posixpath
import re
import zipfile
from pathlib import Path
from urllib.parse import unquote

import pytest

from support import (
    ACTIVITY_SLUGS,
    COURSEWARE,
    DEMO_SLUGS,
    REPO,
    in_release,
    in_stage,
    markdown_files,
    repo_files,
    run,
    strip_code,
)

LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")


def is_external(target: str) -> bool:
    return bool(re.match(r"^[a-z][a-z0-9+.-]*:", target)) or target.startswith("#")


def in_stage_or_assets(path: Path) -> bool:
    parts = path.relative_to(REPO).parts
    return "assets" in parts or "apps" in parts or in_stage(path)


@pytest.mark.parametrize(
    "path",
    [p for p in markdown_files() if not in_stage_or_assets(p)],
    ids=lambda p: p.relative_to(REPO).as_posix(),
)
def test_relative_links_resolve(path: Path) -> None:
    text = strip_code(path.read_text(encoding="utf-8"))
    broken = []
    for target in LINK.findall(text):
        if is_external(target):
            continue
        file_part = unquote(target.split("#", 1)[0])
        if not file_part:
            continue
        resolved = (path.parent / file_part).resolve()
        if not resolved.exists():
            broken.append(target)
        elif in_release(path) and resolved.is_relative_to(REPO) and not in_release(resolved):
            broken.append(f"{target} (not in the class zip)")
    assert broken == []


HTML_URL = re.compile(r'\b(?:href|src)="([^"]*)"')
HTML_ID = re.compile(r'\bid="([^"]*)"')
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def test_class_zip_pages_are_html_whose_links_and_anchors_resolve(tmp_path: Path) -> None:
    """release.sh moves courseware/'s contents to the class zip's root and replaces the course's
    Markdown pages with HTML (build_site.py). Build the zip from the files it holds, then check that
    courseware/ is gone, that only the stage and assets folders keep Markdown, and that every relative
    link and anchor in the HTML, and every link in that Markdown, resolves."""
    archive = tmp_path / "class.zip"
    with zipfile.ZipFile(archive, "w") as out:
        for path in repo_files():
            if in_release(path):
                out.write(path, path.relative_to(REPO).as_posix())
    builder = COURSEWARE / "utils" / "build_site.py"
    built = run(["uv", "run", "--quiet", "--script", str(builder), str(archive)], REPO, timeout=600)
    assert built.returncode == 0, built.stderr

    with zipfile.ZipFile(archive) as zipped:
        names = {n for n in zipped.namelist() if not n.endswith("/")}
        texts = {n: zipped.read(n).decode("utf-8") for n in names if n.endswith((".html", ".md"))}
    folders = {"."}
    for name in names:
        parts = name.split("/")[:-1]
        folders.update("/".join(parts[:i]) for i in range(1, len(parts) + 1))
    assert [n for n in names if n.startswith("courseware/")] == []
    assert {"index.html", "activities/index.html", "demos/index.html", "docs/index.html"} <= names
    # slides/ and outline/ hold their page and their one PDF: the page is the deck or the outline
    # itself, with a link to the PDF. There's no setup folder.
    for folder, pdf, heading in (
        ("slides", "GitHub-Fundamentals-and-Copilot-Slides.pdf", ">Module 1: "),
        ("outline", "GitHub_Fundamentals_and_Copilot_Outline.pdf", ">Objectives</h2>"),
    ):
        assert {n for n in names if n.startswith(f"{folder}/")} == {
            f"{folder}/index.html",
            f"{folder}/{pdf}",
        }
        page = texts[f"{folder}/index.html"]
        assert f'<a href="{pdf}">{pdf}</a>' in page, f"{folder}/index.html doesn't link {pdf}"
        assert heading in page, f"{folder}/index.html doesn't hold its content"
    assert [n for n in names if n.startswith("setup/")] == []
    # The menu lists each demo and activity by name, with no link, and under it a link to each of its
    # two versions.
    home = texts["index.html"]
    menu = home[home.index('<nav class="menu"') : home.index("</nav>")]
    for label, page in (("VS Code", "index.html"), ("Copilot CLI", "README-CLI.html")):
        links = re.findall(rf'<a href="([^"]+)">{label}</a>', menu)
        assert sorted(links) == sorted(
            f"{kind}/{slug}/{page}"
            for kind, slugs in (("activities", ACTIVITY_SLUGS), ("demos", DEMO_SLUGS))
            for slug in slugs
        )
    markdown = [n for n in texts if n.endswith(".md")]
    # The zip's paths are the repo's without courseware/.
    assert [n for n in markdown if not in_stage(COURSEWARE / n) and "/assets/" not in n] == []

    ids = {n: set(HTML_ID.findall(t)) for n, t in texts.items() if n.endswith(".html")}
    broken = []
    for page, text in sorted(texts.items()):
        urls = HTML_URL.findall(text) if page.endswith(".html") else LINK.findall(strip_code(text))
        for url in map(html.unescape, urls):
            if SCHEME.match(url) or url.startswith("/"):
                continue
            path, _, fragment = url.partition("#")
            here = posixpath.dirname(page)
            target = posixpath.normpath(posixpath.join(here, unquote(path))) if path else page
            if target not in names and target not in folders:
                broken.append(f"{page}: {url}")
            elif fragment and target in ids and fragment not in ids[target]:
                broken.append(f"{page}: {url} (no such anchor)")

    # The search results link to these pages and headings.
    with zipfile.ZipFile(archive) as zipped:
        script = zipped.read("site/search-index.js").decode("utf-8")
    entries = json.loads(script.removeprefix("window.COURSE_SEARCH=").rstrip().removesuffix(";"))
    assert entries
    for _title, url, sections in entries:
        target = unquote(url)
        if target not in ids:
            broken.append(f"search index: {url}")
        broken += [
            f"search index: {url}#{a}"
            for _h, a, _t in sections
            if a and a not in ids.get(target, ())
        ]
    assert broken == []


def test_every_diagram_exists_in_svg_png_and_pdf() -> None:
    diagrams = COURSEWARE / "diagrams"
    stems = {
        fmt: {p.stem for p in (diagrams / fmt).glob(f"*.{fmt}")} for fmt in ("svg", "png", "pdf")
    }
    assert stems["svg"], "no diagrams"
    assert stems["svg"] == stems["png"] == stems["pdf"]


def prose_files() -> list[Path]:
    return [p for p in markdown_files() if ".git" not in p.parts]


@pytest.mark.parametrize("path", prose_files(), ids=lambda p: p.relative_to(REPO).as_posix())
def test_no_em_dashes(path: Path) -> None:
    lines = [
        n for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1) if "—" in line
    ]
    assert lines == [], f"em dash on lines {lines}"


EMOJI = re.compile("[\U0001f300-\U0001faff☀-➿⭐⬆⤴⤵〰〽]")


@pytest.mark.parametrize(
    "path", sorted((COURSEWARE / "slides" / "md").glob("*.md")), ids=lambda p: p.name
)
def test_no_emoji_in_decks(path: Path) -> None:
    found = EMOJI.findall(path.read_text(encoding="utf-8"))
    assert found == []


# Students and instructors have Python and pip, not uv: no course material, lab app, or stage folder
# may run or name a uv command or file. Only the maintainers' tools use uv (the utils/ folders,
# validations/, the Deployment Guide).
UV_USE = re.compile(
    r"\buv (?:run|sync|add|lock|export|tool|pip|python)\b|\buv\.lock\b|\buvx\b|astral\.sh"
)
UV_ALLOWED = (
    COURSEWARE / "utils",
    COURSEWARE / "slides" / "utils",
    COURSEWARE / "outline" / "utils",
    COURSEWARE / "validations",
    COURSEWARE / "instructor" / "DEPLOYMENT-GUIDE.md",
)
UV_TEXT_SUFFIXES = {
    ".md",
    ".py",
    ".toml",
    ".txt",
    ".yml",
    ".yaml",
    ".json",
    ".diff",
    ".ps1",
    ".mjs",
}


def course_text_files() -> list[Path]:
    return [
        p
        for p in repo_files()
        if p.is_relative_to(COURSEWARE)
        and p.suffix in UV_TEXT_SUFFIXES
        and not any(p.is_relative_to(allowed) for allowed in UV_ALLOWED)
    ]


def test_course_material_never_needs_uv() -> None:
    offenders = []
    for path in course_text_files():
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if UV_USE.search(line):
                offenders.append(f"{path.relative_to(REPO).as_posix()}:{number}: {line.strip()}")
    assert offenders == []


# Terms the course must never name (the client and its products), kept as hashes so the list itself
# names nothing. Each word of every text file is lowercased, hashed with SHA-256, and looked up here;
# a failure reports only the file and line, never the word.
FORBIDDEN_TERM_HASHES = frozenset(
    {
        "0181138853c6ca79d182ba2324ee7d0751495fe0c9d4a9cad6e5d5f32f245fef",
        "070858badb112e5787ad1277d2fec21357c8de07c66049fd39103ac90be0724f",
        "277ba58c754dc8b891fb485486de31105b45980f4af4603ecb5f75da53378c5a",
        "31f71130a4573566ee222c953fa731b135097fe660e6f8bc5eb7b6c63319515a",
        "363c48e1cc0528a8f2f27c09e826693523fa3ea119860df61931914279cf2204",
        "36b53ead480d41766c568fea0d36d5f9a747789300ac0c8d1a9be07ee02ee6a8",
        "40cb80d6c5ab1ae1be9ab4ba410a7a4d48e521a951e7ab2c55952301037c07e8",
        "40fbedf93949689f31b3b99e3ca419b3ae10da25e08a532d5771f02905e1164b",
        "4e3b97d93e9571d2e499438f04df923825a9a87f0fa1dafb17dec71c72798872",
        "609f30335c29431b66363c28c2bbc02e3bad9a838b37b5315851464234fe2c32",
        "6cac7e547afe8f9cbc660d0bec5f132bed35776448e945dc37d4d26d96903f9b",
        "7280f46a72062dae3d9c27b92afc141688c824c602b674694d9d855455703da2",
        "8dec98d96b81a2b501b48aa39968146c458841ae53d8601d23fd3b571d09032f",
        "c1b425f9ff48b6e7e536fc6fe3a15fb71597036f915832145ad588209c5a726b",
        "e004a0df7845bcfd4dcd747f8f6d7a2fef6e61abd36f94285cfc9273d8cfaad6",
        "e3f46dc1df8b47a16e56ef4eed148e8753f2f764cb069a09d793f3803380446b",
        "f0029b3e965f8a7f261568c2d2599bf3210a8bccd735a7124c2e5a4d5a722bf1",
        "f798c545c96b0c9e13ed3d8bc242fbc15e4ee871552835f3f4b0f0a7ad9020b9",
    }
)
TOKEN = re.compile(r"[a-z0-9]+")


def read_text_file(path: Path) -> str | None:
    """The file's text, or None for a binary file (PDF, PNG, PowerPoint) or a lock file."""
    if path.name == "uv.lock":
        return None
    data = path.read_bytes()
    if b"\0" in data:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def test_no_client_name() -> None:
    digests: dict[str, bool] = {}

    def forbidden(token: str) -> bool:
        if token not in digests:
            digests[token] = (
                hashlib.sha256(token.encode("utf-8")).hexdigest() in FORBIDDEN_TERM_HASHES
            )
        return digests[token]

    offenders = []
    for path in repo_files():
        text = read_text_file(path)
        if text is None:
            continue
        for number, line in enumerate(text.lower().splitlines(), 1):
            if any(forbidden(token) for token in TOKEN.findall(line)):
                offenders.append(f"{path.relative_to(REPO).as_posix()}:{number}")
    assert offenders == [], "a term the course must never name appears at: " + ", ".join(offenders)
