#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""render.py MANUAL.md: the manual as one HTML page on stdout, for reading offline on a phone.

Knows only what the manual uses: a front matter with `updated:`, headings, paragraphs, lists, two-column tables, **bold** and `code`.
"""
import html
import re
import sys

STYLE = """
:root{color-scheme:light dark;--line:#8884}
body{font:17px/1.5 sans-serif;margin:0 auto;max-width:40em;padding:14px 16px 64px;overflow-wrap:anywhere}
h1{font-size:1.5em;line-height:1.25;margin:.4em 0}
h2{font-size:1.2em;margin:1.8em 0 .5em;padding-top:.6em;border-top:1px solid var(--line)}
ul,ol{padding-left:1.3em}li{margin:.4em 0}
table{border-collapse:collapse;width:100%}
th,td{border-bottom:1px solid var(--line);padding:.5em .6em .5em 0;vertical-align:top;text-align:left}
th{font-size:.85em;opacity:.7}td:first-child{width:40%}
nav a{display:block;padding:.45em 0}a{color:inherit}
.date{opacity:.7;font-size:.85em}
"""


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


def render(source):
    front = re.match(r"---\n(.*?)\n---\n", source, re.S)
    updated = re.search(r"^updated: (\S+)", front[1], re.M)[1]
    out, toc, open_tags, title = [], [], [], ""

    def close():
        while open_tags:
            out.append("</%s>" % open_tags.pop())

    for line in source[front.end():].split("\n"):
        heading = re.match(r"(#{1,2}) (.*)", line)
        item = re.match(r"(- |\d+\. )(.*)", line)
        if heading:
            close()
            if len(heading[1]) == 1:
                title = heading[2]
                out.append("<h1>%s</h1>" % inline(title))
                out.append('<p class="date">Updated %s</p>\n<!--toc-->' % updated)
            else:
                anchor = re.sub(r"[^a-z0-9]+", "-", heading[2].lower()).strip("-")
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
    close()
    body = "\n".join(out).replace("<!--toc-->", "<nav>%s</nav>" % "".join(toc))
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            "<title>Manual</title>\n<style>%s</style>\n</head>\n<body>\n%s\n</body>\n</html>\n" % (STYLE, body))


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        sys.stdout.write(render(f.read()))
