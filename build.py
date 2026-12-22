#!/usr/bin/env python3
"""Turns the support and privacy texts and the guides in guides-src/ into pages:
build.py <folder with support.md and privacy-policy.md>.
Handles only what those files use: headings, paragraphs, "-" lists, **bold**, `code` and [links](url)."""
import html, re, sys, pathlib

def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
    return re.sub(r"\[(.+?)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', text)

def body(markdown):
    out, items = [], []
    def flush():
        if items: out.append("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"); items.clear()
    for block in re.split(r"\n\s*\n", markdown.strip()):
        lines = block.strip().split("\n")
        if all(l.startswith("- ") for l in lines):
            items.extend(inline(l[2:]) for l in lines); continue
        flush()
        if lines[0].startswith("## "): out.append(f"<h2>{inline(lines[0][3:])}</h2>")
        elif lines[0].startswith("# "): out.append(f"<h1>{inline(lines[0][2:])}</h1>")
        else: out.append(f"<p>{inline(' '.join(lines))}</p>")
    flush()
    return "\n".join(out)

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="img/icon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top"><a class="brand" href="./"><img src="img/icon.png" alt="" width="32" height="32">Storage Atlas</a>
<nav><a href="./#guides">Guides</a><a href="support.html">Support</a><a href="privacy-policy.html">Privacy</a></nav></header>
<main class="text">
{body}
</main>
<footer class="foot"><a href="./">Storage Atlas</a><a href="support.html">Support</a><a href="privacy-policy.html">Privacy</a></footer>
</body>
</html>
"""

source = pathlib.Path(sys.argv[1]); here = pathlib.Path(__file__).parent
pages = [source / "support.md", source / "privacy-policy.md"] + sorted((here / "guides-src").glob("*.md"))
for path in pages:
    name, markdown = path.stem, path.read_text()
    title = re.search(r"^# (.+)$", markdown, re.M).group(1)
    assert "](" not in re.sub(r"\[(.+?)\]\((https?://[^)\s]+)\)", "", markdown), f"{name}: a link the converter does not handle"
    first = next(b for b in re.split(r"\n\s*\n", markdown) if not b.startswith("#"))
    description = html.escape(re.sub(r"[*`]|\[(.+?)\]\(.+?\)", r"\1", " ".join(first.split()))[:155], quote=True)
    (here / f"{name}.html").write_text(PAGE.format(title=html.escape(title), description=description, body=body(markdown)))
    print("wrote", name + ".html")
