#!/usr/bin/env python3
"""Cheap pre-check of a diff against the rules in rules/: it scans only the
lines the change adds, so old code never shows up. No dependency.

Usage: precheck.py <repo> [--base <commit>] [--skip <path> ...]
Without --base, it checks the working tree against HEAD, untracked files
included. --skip leaves out files (the user's baseline work).

Each hit starts with the rule file and section it comes from. WARNING is a
likely violation: read the rule and report it unless an exception applies.
INFO is a pointer: report it only if the rule is really broken. No hit does
not mean clean; the review still happens.
"""
import argparse
import re
import subprocess
from pathlib import Path

STYLE = (".scss", ".css")
CODE = (".py", ".js", ".xml", ".scss", ".css")

# (extensions, severity, regex, message[, path regex, excluded path regex])
SNIPPETS = r"/snippets/|/theme_|/views/snippets"
EDITOR_JS = r"(^|/)(html_builder|html_editor|website\w*)/static/src/"
RULES = [
    # scss.md
    (STYLE, "INFO", r"!important",
     "scss.md > No !important: keep specificity low so themes can override"),
    (STYLE, "INFO", r":root\b",
     "scss.md > Never define CSS variables on :root"),
    (STYLE, "INFO", r"(?<![\w&-])#[0-9a-fA-F]{3,8}\b|\brgba?\(",
     "scss.md > Variables, not literals: no hardcoded colors"),
    (STYLE, "WARNING", r"^\s*z-index\s*:\s*\d{3,}",
     "scss.md > Variables, not literals: a z-index variable plus an offset"),
    ((".scss",), "WARNING", r"@media[^{]*\d+px",
     "scss.md > Mobile: use the Bootstrap breakpoint mixins, not pixel media queries"),
    (STYLE, "INFO", r"^[^:]*\.o_we_\w+[^;]*\{?\s*$",
     "scss.md > Class names: never use the obsolete o_we_ prefix for a new class"),
    (STYLE, "WARNING", r":not\(:has\(>\s*\*\)\)",
     "scss.md > Precise selectors: use :empty"),
    (STYLE, "INFO", r":has\(",
     "scss.md > Precise selectors: avoid :has(), toggle a class instead"),
    # principles.md
    (CODE, "WARNING", r"[–—‘’“”…]",
     "principles.md > Code comments: ASCII punctuation only"),
    ((".py", ".js", ".scss", ".xml"), "WARNING", r"\bTODO\b(?!.*\bmaster\b)",
     "principles.md > Code comments: no TODO (except the stable 'TODO master')"),
    ((".py", ".js"), "INFO", r"^(?=.{80})(?!.*https?://)\s*(#|//|/?\*|\"\"\"\w)",
     "principles.md > Code comments: keep every line under 80 columns"),
    ((".js",), "WARNING", r"\bconsole\.(log|debug)\(|\bdebugger\b",
     "principles.md > No dead code: no debug output"),
    ((".py",), "WARNING", r"^\s*(print|breakpoint)\(|\bpdb\b",
     "principles.md > No dead code: no debug output"),
    # web.md
    ((".js",), "WARNING", r"(querySelector(All)?|closest|matches)\([^)]*aria-label",
     "web.md > Identify things by keys made for it, never aria-label"),
    ((".xml",), "INFO", r"t-key=\"([^\"]*_index|index|i)\"",
     "web.md > In deletable lists, key rows by a stable id, never by index"),
    # translations.md
    ((".js",), "WARNING", r"\b_t\(\s*[^\"'\s)]",
     "translations.md > JavaScript: _t takes a string literal, values as placeholders"),
    ((".js",), "WARNING", r"\b_t\([^()]*\)\s*\+|\+\s*_t\(",
     "translations.md > JavaScript: no sentence glued from translated pieces"),
    ((".py",), "WARNING", r"(\b_|\._|\b_lt)\(\s*f[\"']",
     "translations.md > Python: no f-string inside _()"),
    ((".py",), "WARNING", r"\b_\(\s*[\"'][^\"']*[\"']\s*\)\s*(%|\.format\()",
     "translations.md > Python: values go inside the call, not through % or .format()"),
    ((".xml",), "WARNING",
     r"data-oe-translation-(state|source-sha)|\bo_translatable_(attribute|text)\b|\bo_translation_select\b|\bo_savable_attribute\b",
     "translations.md > Sentences in website views: the framework adds this marker, never write it"),
    ((".xml",), "INFO",
     r"<[A-Z][\w.]*\b[^>]*\s(label|title|tooltip|placeholder)=\"[^\"]*'[A-Z][a-z][^'\"]*'",
     "translations.md > Owl and QWeb templates: literal text on a component prop uses .translate"),
    (STYLE, "INFO", r"white-space\s*:\s*nowrap",
     "translations.md > Long translations: no nowrap on translatable text"),
    # accessibility.md
    (STYLE, "WARNING", r"\boutline\s*:\s*(none|0)\b",
     "accessibility.md > Keep a visible focus; adjust it with an offset"),
    ((".xml",), "INFO", r"<(div|span)\b[^>]*\bt-on-click\b",
     "accessibility.md > A button for an action, a link for navigation, never a clickable div"),
    ((".xml",), "INFO", r"(?<=\s)autofocus\b(?!\s*=\s*\"(0|false)\")",
     "accessibility.md > Avoid autofocus", None, r"(^|/)(html_builder|html_editor)/"),
    # python.md
    ((".py",), "WARNING", r"\brequest\.(env|website|httprequest|session)\b",
     "python.md > Models never read request", r"/models/", r"ir_http\.py$"),
    ((".py",), "WARNING", r"\bget_current_website\(",
     "python.md > The current website is self.env.website"),
    ((".py",), "WARNING", r"\[[\"']website[\"']\]\.search\(\s*\[\]\s*,\s*limit=1",
     "python.md > Never fall back to the first website found", None, r"/tests/"),
    # builder.md
    ((".js",), "INFO", r"\bdocument\.querySelector|\bwindow\.getComputedStyle\(",
     "builder.md > Reach edited content through this.editable and the iframe's window",
     EDITOR_JS, r"/tests/"),
    # snippets.md
    ((".xml",), "INFO", r"\bt-call=\"website\.s_[a-z0-9_]+\"",
     "snippets.md > Structure: a snippet is called with t-snippet-call, never t-call"),
    ((".xml",), "WARNING",
     r"class=\"[^\"]*\b(bg-(white|black|dark|light|primary|secondary)|text-(white|black|dark|light))\b",
     "snippets.md > Markup the builder can edit: color presets (o_cc*), not Bootstrap color classes",
     SNIPPETS),
    ((".xml",), "INFO",
     r"class=\"[^\"]*\bcol-12\b[^\"]*\bcol-lg-\d+|class=\"[^\"]*\bcol-lg-\d+[^\"]*\bcol-12\b",
     "snippets.md > Markup the builder can edit: never col-12 next to col-lg-*", None, r"/static/"),
    ((".xml",), "WARNING", r"class=\"[^\"]*\bo_text_columns\b",
     "snippets.md > Markup the builder can edit: a row, not o_text_columns", SNIPPETS),
    ((".xml",), "INFO",
     r"class=\"[^\"]*\b(col-lg-\d+|o_grid_item|card-body|container)\b[^\"]*\btext-center\b"
     r"|class=\"[^\"]*\btext-center\b[^\"]*\b(col-lg-\d+|o_grid_item|card-body|container)\b",
     "snippets.md > Markup the builder can edit: text-align on each text element, not a wrapper",
     None, r"/static/"),
    # tests.md
    ((".py", ".js"), "INFO", r"\b(def test_\w+_tour\b|\.add\(\s*[\"']\w+_tour[\"'])",
     "tests.md > Names: no _tour suffix"),
]


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", repo, *args], capture_output=True, text=True, check=True,
    ).stdout


def added_lines(repo, base):
    """Yield (path, line number, text) for every line the change adds."""
    path, lineno = None, 0
    for line in git(repo, "diff", "-U0", "--no-color", base or "HEAD").splitlines():
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("@@"):
            lineno = int(re.search(r"\+(\d+)", line).group(1))
        elif line.startswith("+") and path:
            yield path, lineno, line[1:]
            lineno += 1
    if not base:
        for path in git(repo, "ls-files", "--others", "--exclude-standard").splitlines():
            try:
                text = (Path(repo) / path).read_text()
            except (UnicodeDecodeError, IsADirectoryError):
                continue
            for lineno, line in enumerate(text.splitlines(), 1):
                yield path, lineno, line


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("repo")
    parser.add_argument("--base")
    parser.add_argument("--skip", nargs="*", default=[])
    args = parser.parse_args()
    rules = []
    for ext, sev, rx, msg, *paths in RULES:
        only, excluded = (paths + [None, None])[:2]
        rules.append((ext, sev, re.compile(rx), msg,
                      only and re.compile(only), excluded and re.compile(excluded)))
    hits = 0
    for path, lineno, text in added_lines(args.repo, args.base):
        if path in args.skip or "/static/lib/" in path:
            continue
        for ext, sev, regex, msg, only, excluded in rules:
            if (path.endswith(ext) and regex.search(text)
                    and not (only and not only.search(path))
                    and not (excluded and excluded.search(path))):
                print(f"{path}:{lineno} {sev} {msg}")
                hits += 1
    print(f"{hits} hit(s)")


if __name__ == "__main__":
    main()
