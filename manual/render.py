#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""render.py MANUAL.md: the manual as one HTML page on stdout, for reading offline on a phone.
render.py --skills DIR: what the agents know, every skill in DIR, as the page the manual links to (agents.html).

Knows only what these texts use: a front matter, headings, paragraphs, lists, tables, code blocks, links, **bold** and `code`.
"""
import html
import pathlib
import re
import sys

# A chapter of the manual and the agents' page on the same subject. One subject, two readers: what the owner does stands
# in the manual, how to look inside and repair stands in the skill.
AGENTS = {
    "get-around": "shell", "sound-volume-and-the-slider": "sound", "type-and-dictate": "keyboard", "talk-to-the-agent-the-audio-button": "sound",
    "lock-and-unlock": "lock",
    "battery-and-sleep": "battery", "updates": "updates", "go-back-after-a-bad-update": "updates",
    "settings-you-might-look-for": "omamobile-settings", "back-up-your-phone": "backup", "profiles": "omamobile-settings-reference", "network": "network", "if-something-goes-wrong": "omamobile-phone",
}

STYLE = """
:root{color-scheme:light dark;--line:#8884}
body{font:17px/1.5 sans-serif;margin:0 auto;max-width:40em;padding:14px 16px 64px;overflow-wrap:anywhere}
h1{font-size:1.5em;line-height:1.25;margin:.4em 0}
h2{font-size:1.2em;margin:1.8em 0 .5em;padding-top:.6em;border-top:1px solid var(--line)}
ul,ol{padding-left:1.3em}li{margin:.4em 0}
table{border-collapse:collapse;width:100%}
th,td{border-bottom:1px solid var(--line);padding:.5em .6em .5em 0;vertical-align:top;text-align:left}
th{font-size:.85em;opacity:.7}td:first-child{width:40%}
pre{overflow-x:auto;overflow-wrap:normal;font-size:.8em;line-height:1.45;padding:.7em;border:1px solid var(--line);border-radius:6px}
h3{font-size:1.05em;margin:1.3em 0 .4em}.more a{display:inline-block;padding:.5em 0;font-size:.85em}
nav a{display:block;padding:.45em 0}a{color:inherit}
.date{opacity:.7;font-size:.85em}
"""


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


def anchor_of(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def page(title, body):
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            "<title>%s</title>\n<style>%s</style>\n</head>\n<body>\n%s\n</body>\n</html>\n" % (title, STYLE, body))


def skill_name(path):
    """SKILL.md goes by its folder, reference/sound.md by its own name, a lone reference.md by both"""
    if path.name == "SKILL.md":
        return path.parent.name
    return path.parent.name + "-reference" if path.name == "reference.md" else path.stem


def blocks(source, link):
    """the wrapped Markdown of the skills, block by block"""
    out, listing, table, text = [], None, False, None

    def flush():
        nonlocal text
        if text is not None:
            tag, words = text
            out.append("<%s>%s</%s>" % (tag, link(inline(" ".join(words))), tag))
            text = None

    def close():
        nonlocal listing, table
        flush()
        if listing:
            out.append("</%s>" % listing)
        if table:
            out.append("</table>")
        listing, table = None, False

    lines = iter(source.split("\n"))
    for line in lines:
        bare = line.strip()
        item = re.match(r"\s*(- |\d+\. )(.*)", line)
        heading = re.match(r"(#+) (.*)", line)
        if bare.startswith("```"):
            flush()
            code = []
            for line in lines:
                if line.strip().startswith("```"):
                    break
                code.append(line)
            out.append("<pre>%s</pre>" % html.escape("\n".join(code), quote=False))
        elif heading:
            close()
            if len(heading[1]) > 1:
                out.append("<h3>%s</h3>" % inline(heading[2]))
        elif bare.startswith("|"):
            cells = [c.strip().replace("\0", "|") for c in bare.replace("\\|", "\0").strip("|").split("|")]
            if all(set(c) <= set("-:") for c in cells):
                continue
            tag = "td" if table else "th"
            if not table:
                close()
                out.append("<table>")
                table = True
            out.append("<tr>%s</tr>" % "".join("<%s>%s</%s>" % (tag, link(inline(c)), tag) for c in cells))
        elif item:
            kind = "ul" if item[1] == "- " else "ol"
            flush()
            if listing != kind:
                close()
                out.append("<%s>" % kind)
                listing = kind
            text = ("li", [item[2]])
        elif not bare:
            flush()
        elif text:
            text[1].append(bare)
        else:
            if not line.startswith(" "):
                close()
            text = ("p", [bare])
    close()
    return "\n".join(out)


def render_skills(folder):
    out, toc = [], []
    root = pathlib.Path(folder)
    for skill in sorted(p for p in root.iterdir() if p.is_dir()):
        for path in [skill / "SKILL.md", *sorted(p for p in skill.rglob("*.md") if p.name != "SKILL.md")]:
            name = skill_name(path)

            def link(text, here=path.parent):
                def one(m):
                    if m[2].startswith("http"):
                        return '<a href="%s">%s</a>' % (m[2], m[1])
                    return '<a href="#%s">%s</a>' % (skill_name((here / m[2]).resolve()), m[1])
                return re.sub(r"\[([^\]]+)\]\(([^)#]+)(?:#[^)]*)?\)", one, text)

            source = re.sub(r"\A---\n.*?\n---\n", "", path.read_text(encoding="utf-8"), flags=re.S)
            title = re.search(r"^# (.*)", source, re.M)
            title = title[1] if title else name
            toc.append('<a href="#%s">%s</a>' % (name, inline(title)))
            out.append('<h2 id="%s">%s</h2>\n%s' % (name, inline(title), blocks(source, link)))
    return page("What your agents know", "<h1>What your agents know</h1>\n"
                "<p>The instructions the agents on this phone work from, word for word. You don't need them to use the phone.</p>\n"
                '<p><a href="index.html">Back to the manual</a></p>\n<nav>%s</nav>\n%s' % ("".join(toc), "\n".join(out)))


def render(source):
    front = re.match(r"---\n(.*?)\n---\n", source, re.S)
    updated = re.search(r"^updated: (\S+)", front[1], re.M)[1]
    out, toc, open_tags, chapter = [], [], [], None
    left = dict(AGENTS)

    def close():
        while open_tags:
            out.append("</%s>" % open_tags.pop())

    def end_chapter():
        close()
        if chapter in left:
            out.append('<p class="more"><a href="agents.html#%s">What your agents know about this</a></p>' % left.pop(chapter))

    for line in source[front.end():].split("\n"):
        heading = re.match(r"(#{1,2}) (.*)", line)
        item = re.match(r"(- |\d+\. )(.*)", line)
        if heading:
            end_chapter()
            if len(heading[1]) == 1:
                out.append("<h1>%s</h1>" % inline(heading[2]))
                out.append('<p class="date">Updated %s</p>\n<!--toc-->' % updated)
            else:
                chapter = anchor = anchor_of(heading[2])
                toc.append('<a href="#%s">%s</a>' % (anchor, inline(heading[2])))
                out.append('<h2 id="%s">%s</h2>' % (anchor, inline(heading[2])))
        elif line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if all(set(c) <= set("-:") for c in cells):
                continue
            head = "table" not in open_tags
            if head:
                close()
                out.append("<table>")
                open_tags.append("table")
            tag = "th" if head else "td"
            out.append("<tr>%s</tr>" % "".join("<%s>%s</%s>" % (tag, inline(c), tag) for c in cells))
        elif item:
            kind = "ul" if item[1] == "- " else "ol"
            if open_tags[:1] != [kind]:
                close()
                out.append("<%s>" % kind)
                open_tags.append(kind)
            out.append("<li>%s</li>" % inline(item[2]))
        elif line.startswith("  ") and line.strip() and open_tags:
            out[-1] = out[-1].replace("</li>", "<br>%s</li>" % inline(line.strip()))
        elif line.strip():
            close()
            out.append("<p>%s</p>" % inline(line))
        else:
            close()
    end_chapter()
    if left:
        sys.exit("render.py: no such chapter in the manual: " + ", ".join(left))
    toc.append('<a href="agents.html">What your agents know</a>')
    return page("Manual", "\n".join(out).replace("<!--toc-->", "<nav>%s</nav>" % "".join(toc)))


if __name__ == "__main__":
    if sys.argv[1] == "--skills":
        sys.stdout.write(render_skills(sys.argv[2]))
    else:
        with open(sys.argv[1], encoding="utf-8") as f:
            sys.stdout.write(render(f.read()))
