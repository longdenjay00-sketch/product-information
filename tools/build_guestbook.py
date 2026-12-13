"""Build guestbook.html from GitHub issues JSON (or an empty list).

Usage: python3 -I tools/build_guestbook.py [issues.json]
Every field is HTML-escaped: entries are written by strangers.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SIGN_URL = ("https://github.com/longdenjay00-sketch/product-information"
            "/issues/new?template=guestbook.yml")


def fields(body):
    """Parse an issue-form body: '### Heading\\n\\nvalue' sections."""
    out = {}
    for m in re.finditer(r"^### (.+?)\n+(.*?)(?=^### |\Z)", body or "", re.S | re.M):
        val = m.group(2).strip()
        out[m.group(1).strip().lower()] = "" if val == "_No response_" else val
    return out


def esc(s, limit):
    s = (s or "").strip()[:limit]
    return html.escape(s).replace("\n", "<br>\n")


def entry(issue):
    f = fields(issue.get("body"))
    name = esc(f.get("your name") or issue["user"]["login"], 60)
    where = esc(f.get("where are you from?"), 60)
    found = esc(f.get("how did you find this site?"), 80)
    msg = esc(f.get("message"), 1000)
    date = issue["created_at"][:10]
    rows = f'<tr><td bgcolor="#000080"><font face="Arial" size="2" color="#FFFF00"><b>{name}</b></font>'
    if where:
        rows += f' <font face="Arial" size="1" color="#FFFFFF">from {where}</font>'
    rows += f' <font face="Arial" size="1" color="#C0C0C0">({date})</font></td></tr>\n'
    rows += f'<tr><td bgcolor="#FFFFFF"><font face="Arial" size="2">{msg}</font>'
    if found:
        rows += f'<br><font face="Arial" size="1" color="#808080">Found us: {found}</font>'
    rows += "</td></tr>\n"
    return rows


def main():
    issues = []
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as fh:
            issues = json.load(fh)
    issues = [i for i in issues if "pull_request" not in i]
    issues.sort(key=lambda i: i["created_at"], reverse=True)

    if issues:
        body = "".join(entry(i) for i in issues)
    else:
        body = ('<tr><td bgcolor="#FFFFFF" align="center"><font face="Arial" size="2">'
                'No entries yet. Be the first to sign!</font></td></tr>\n')

    page = f"""<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>Guestbook - Red-Eared Slider Product Information</title>
</head>
<body bgcolor="#008080" text="#000000" link="#0000FF" vlink="#800080">

<marquee bgcolor="#000000" scrollamount="4"><font face="Courier New" color="#FFFF00" size="3"><b>*** Thanks for signing my guestbook!!! *** Come back soon *** </b></font></marquee>

<center>
<table width="600" border="2" cellpadding="8" cellspacing="0" bgcolor="#C0C0C0">
<tr><td bgcolor="#000080" align="center">
<font face="Arial" color="#FFFFFF" size="5"><b>~*~ Guestbook ~*~</b></font>
</td></tr>
<tr><td align="center">
<img src="src/img/turtle.gif" width="128" height="52" alt="turtle"><br>
<font face="Arial" size="2">{len(issues)} {"entry" if len(issues) == 1 else "entries"} so far.
<b><a href="{SIGN_URL}">Sign the guestbook!</a></b><br>
<font size="1">(You need a free GitHub account to sign.)</font></font>
</td></tr>
<tr><td>
<table width="100%" border="1" cellpadding="4" cellspacing="0">
{body}</table>
</td></tr>
<tr><td align="center">
<font face="Arial" size="2"><a href="index.html">&lt;&lt; Back to the home page</a></font>
</td></tr>
</table>
</center>

</body>
</html>
"""
    with open(os.path.join(ROOT, "guestbook.html"), "w") as fh:
        fh.write(page)
    print(f"guestbook.html: {len(issues)} entries")


if __name__ == "__main__":
    main()
