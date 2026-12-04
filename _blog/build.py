#!/usr/bin/env python3
"""Build the /blog pages from the markdown sources in _blog/posts/.

Usage:  python3 _blog/build.py
Needs:  pip install markdown pymdown-extensions pyyaml

Every post is a markdown file with a small front matter block:

    ---
    title: Post title
    date: 2021-10-28
    tags: [tag-a, tag-b]
    description: One-line summary shown in the post list.
    ---

The file name becomes the URL: _blog/posts/foo.md -> /blog/foo/
To remove a post, delete its markdown file and run this script again.

Everything under blog/ is generated and gets wiped on every build, so edit
the sources here instead. GitHub Pages skips directories that start with an
underscore, which keeps _blog/ itself out of the published site.
"""

import datetime
import html
import re
import shutil
from pathlib import Path

import markdown
import yaml
from pymdownx import slugs

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_blog" / "posts"
OUT = ROOT / "blog"

# --- Site settings: edit these -------------------------------------------
AUTHOR = "Your Name"
LANG = "en"                       # <html lang>, e.g. "en" or "zh-CN"
BLOG_TITLE = "Blog"
BLOG_DESCRIPTION = "Notes and posts by Your Name."
PREV_LABEL = "Previous"
NEXT_LABEL = "Next"
# Full address of your site without a trailing slash, e.g. "https://yourname.github.io".
# Used for canonical links and link previews; leave empty to skip them.
SITE_URL = ""
# Path of your CV relative to the site root, e.g. "assets/cv/your_cv.pdf".
# Adds a CV link to the top bar; leave empty to hide it.
CV_PATH = ""
# Path of an image for link previews relative to the site root (png or jpg); optional.
OG_IMAGE = ""
# Optional short note shown next to a year heading in the post list,
# e.g. {2021: "Notes from my undergraduate years"}.
YEAR_NOTES = {}
# -------------------------------------------------------------------------

CDN = "https://cdnjs.cloudflare.com/ajax/libs"

FENCE = re.compile(r"^\s*(```|~~~)")
LIST_ITEM = re.compile(r"^\s*([-*+]|\d+\.)\s+\S")


def normalize(text):
    """Make loosely written markdown (as accepted by Hexo) safe for python-markdown.

    Lists and display math must be separated from the paragraph above them by a
    blank line, otherwise they are swallowed into that paragraph.
    """
    out = []
    in_fence = False
    in_math = False
    for line in text.split("\n"):
        prev = out[-1] if out else ""
        stripped = line.strip()
        if FENCE.match(line):
            in_fence = not in_fence
        elif in_fence:
            pass
        elif stripped == "$$":
            if not in_math and prev.strip():
                out.append("")
            out.append(line)
            if in_math:
                out.append("")
            in_math = not in_math
            continue
        elif in_math:
            pass
        elif re.fullmatch(r"\$\$.+\$\$", stripped):
            if prev.strip():
                out.append("")
            out.append(line)
            out.append("")
            continue
        elif LIST_ITEM.match(line) and prev.strip() and not LIST_ITEM.match(prev) and (
                FENCE.match(prev) or not prev.startswith((" ", "\t"))):
            out.append("")
        out.append(line)
    return "\n".join(out)


def make_markdown():
    return markdown.Markdown(
        extensions=[
            "pymdownx.superfences",
            "pymdownx.highlight",
            "pymdownx.arithmatex",
            "pymdownx.tilde",
            "pymdownx.betterem",
            "tables",
            "nl2br",
            "sane_lists",
            "toc",
        ],
        extension_configs={
            # Code is highlighted in the browser by highlight.js, math by KaTeX.
            "pymdownx.highlight": {"use_pygments": False},
            "pymdownx.arithmatex": {"generic": True, "smart_dollar": False},
            "toc": {"slugify": slugs.slugify(case="lower")},
        },
    )


def load_posts():
    posts = []
    for path in sorted(SRC.glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        match = re.match(r"^---\s*\n(.*?)\n---\s*\n", raw, re.S)
        if not match:
            raise SystemExit(f"{path.name}: missing front matter")
        meta = yaml.safe_load(match.group(1)) or {}
        if "title" not in meta or "date" not in meta:
            raise SystemExit(f"{path.name}: front matter needs title and date")

        date = meta["date"]
        if isinstance(date, datetime.datetime):
            date = date.date()
        elif not isinstance(date, datetime.date):
            date = datetime.date.fromisoformat(str(date)[:10])

        tags = meta.get("tags") or []
        if isinstance(tags, str):
            tags = [tags]

        md = make_markdown()
        body = md.convert(normalize(raw[match.end():]))

        description = str(meta.get("description") or "").strip()
        if not description:
            text = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<pre.*?</pre>", "", body, flags=re.S)))
            description = " ".join(text.split())[:80]

        posts.append({
            "slug": path.stem,
            "title": str(meta["title"]).strip(),
            "date": date,
            "tags": [str(t) for t in tags],
            "description": description,
            "body": body,
            "has_math": 'class="arithmatex"' in body,
            "has_code": "<pre" in body,
        })
    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)
    return posts


def esc(text):
    return html.escape(text, quote=True)


def render_page(*, root, title, description, path, main, math=False, code=False):
    """Wrap page content in the shared chrome.

    `root` is the relative path to the site root, `path` the page's path on the site.
    """
    head_extra = ""
    scripts = ""
    link_meta = ""
    if SITE_URL:
        link_meta += f'\n  <link rel="canonical" href="{esc(SITE_URL + path)}" />'
        link_meta += f'\n  <meta property="og:url" content="{esc(SITE_URL + path)}">'
        if OG_IMAGE:
            link_meta += f'\n  <meta property="og:image" content="{esc(SITE_URL + "/" + OG_IMAGE)}">'
    cv_link = ""
    if CV_PATH:
        cv_link = f'\n        <a class="nav-link" href="{root}{esc(CV_PATH)}" target="_blank" rel="noopener">CV</a>'
    year = datetime.date.today().year
    if math:
        head_extra += f'\n  <link rel="stylesheet" href="{CDN}/KaTeX/0.16.9/katex.min.css" crossorigin="anonymous">'
        scripts += f"""
  <script defer src="{CDN}/KaTeX/0.16.9/katex.min.js" crossorigin="anonymous"></script>
  <script defer src="{CDN}/KaTeX/0.16.9/contrib/auto-render.min.js" crossorigin="anonymous"></script>
  <script>
    document.addEventListener('DOMContentLoaded', function() {{
      document.querySelectorAll('.arithmatex').forEach(function(el) {{
        renderMathInElement(el, {{
          delimiters: [
            {{ left: '\\\\[', right: '\\\\]', display: true }},
            {{ left: '\\\\(', right: '\\\\)', display: false }}
          ],
          throwOnError: false,
          strict: 'ignore'
        }});
      }});
    }});
  </script>"""
    if code:
        scripts += f"""
  <script defer src="{CDN}/highlight.js/11.9.0/highlight.min.js" crossorigin="anonymous"></script>
  <script>
    document.addEventListener('DOMContentLoaded', function() {{
      hljs.highlightAll();
    }});
  </script>"""

    return f"""<!DOCTYPE html>
<!-- Generated by _blog/build.py. Do not edit; change _blog/posts/*.md and rebuild. -->
<html lang="{LANG}">

<head>
  <title>{esc(title)}</title>

  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(AUTHOR)}">

  <meta property="og:type" content="article">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta name="twitter:card" content="summary">{link_meta}

  <link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml">

  <!-- Apply the saved theme before first paint to avoid a light/dark flash -->
  <script>
    (function() {{
      var saved = null;
      try {{ saved = localStorage.getItem('theme'); }} catch (e) {{}}
      var dark = saved ? saved === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches;
      document.documentElement.setAttribute('data-theme', dark ? 'dark' : 'light');
      document.documentElement.classList.add('js');
    }})();
  </script>

  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap" rel="stylesheet">

  <!-- Icons -->
  <script src="https://kit.fontawesome.com/a860a211d3.js" crossorigin="anonymous"></script>

  <link rel="stylesheet" href="{root}assets/css/theme-luka.css">
  <link rel="stylesheet" href="{root}assets/css/blog.css">{head_extra}

</head>

<body class="theme-luka page-blog">

  <!-- Top Navigation Bar -->
  <nav class="top-nav">
    <div class="nav-container">
      <div class="nav-left">
        <a href="{root}">Home</a>
      </div>
      <div class="nav-right">
        <a class="nav-link active" href="{root}blog/">Blog</a>{cv_link}
        <button id="themeToggle" class="theme-toggle" title="Toggle theme" aria-label="Toggle theme">
          <i class="fa-solid fa-moon"></i>
        </button>
      </div>
    </div>
  </nav>

  <main class="blog-main">
{main}
  </main>

  <footer class="site-footer">
    <p>
      &copy; {year} {esc(AUTHOR)}. All rights reserved.
      <br>
      <span class="template-credit"><a href="https://github.com/wzsyyh/luka-homepage-template">Luka Homepage Template</a> by <a href="https://wzsyyh.github.io/">Yuheng Yang</a></span>
    </p>
  </footer>

  <script src="{root}assets/js/theme.js"></script>{scripts}

</body>

</html>
"""


def render_index(posts):
    groups = []
    for post in posts:
        if not groups or groups[-1][0] != post["date"].year:
            groups.append((post["date"].year, []))
        groups[-1][1].append(post)

    parts = [f"""    <header class="blog-header">
      <h1 class="blog-title">{esc(BLOG_TITLE)}</h1>
    </header>
"""]
    for year, items in groups:
        note = YEAR_NOTES.get(year)
        note_html = f'\n        <p class="post-year-note">{esc(note)}</p>' if note else ""
        parts.append(f"""    <section class="post-year">
      <div class="post-year-head">
        <h2 class="post-year-title">{year}</h2>{note_html}
      </div>
      <ul class="post-list">""")
        for post in items:
            parts.append(f"""        <li>
          <a class="post-item" href="{esc(post["slug"])}/">
            <time class="post-item-date" datetime="{post["date"].isoformat()}">{post["date"].strftime("%m-%d")}</time>
            <span class="post-item-body">
              <span class="post-item-title">{esc(post["title"])}</span>
              <span class="post-item-desc">{esc(post["description"])}</span>
            </span>
          </a>
        </li>""")
        parts.append("      </ul>\n    </section>\n")

    return render_page(
        root="../",
        title=f"{BLOG_TITLE} - {AUTHOR}",
        description=BLOG_DESCRIPTION,
        path="/blog/",
        main="\n".join(parts),
    )


def render_post(post, newer, older):
    tags = "".join(f'<span class="post-tag">{esc(t)}</span>' for t in post["tags"])
    nav = ""
    if newer or older:
        links = ""
        if older:
            links += f"""
        <a class="post-nav-link prev" href="../{esc(older["slug"])}/">
          <span class="post-nav-label"><i class="fa-solid fa-arrow-left"></i> {esc(PREV_LABEL)}</span>
          <span class="post-nav-title">{esc(older["title"])}</span>
        </a>"""
        if newer:
            links += f"""
        <a class="post-nav-link next" href="../{esc(newer["slug"])}/">
          <span class="post-nav-label">{esc(NEXT_LABEL)} <i class="fa-solid fa-arrow-right"></i></span>
          <span class="post-nav-title">{esc(newer["title"])}</span>
        </a>"""
        nav = f'\n      <nav class="post-nav" aria-label="Posts">{links}\n      </nav>'

    main = f"""    <article class="post">
      <a class="post-back" href="../"><i class="fa-solid fa-arrow-left"></i> {esc(BLOG_TITLE)}</a>
      <header class="post-header">
        <h1 class="post-title">{esc(post["title"])}</h1>
        <p class="post-meta">
          <time datetime="{post["date"].isoformat()}">{post["date"].isoformat()}</time>
          {tags}
        </p>
      </header>
      <div class="prose">
{post["body"]}
      </div>{nav}
    </article>"""

    return render_page(
        root="../../",
        title=f'{post["title"]} - {AUTHOR}',
        description=post["description"],
        path=f'/blog/{post["slug"]}/',
        main=main,
        math=post["has_math"],
        code=post["has_code"],
    )


def main():
    posts = load_posts()

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / "index.html").write_text(render_index(posts), encoding="utf-8")

    for i, post in enumerate(posts):
        newer = posts[i - 1] if i > 0 else None
        older = posts[i + 1] if i + 1 < len(posts) else None
        target = OUT / post["slug"]
        target.mkdir()
        (target / "index.html").write_text(render_post(post, newer, older), encoding="utf-8")

    print(f"Built {len(posts)} posts into {OUT.relative_to(ROOT)}/")
    for post in posts:
        print(f'  {post["date"]}  /blog/{post["slug"]}/  {post["title"]}')


if __name__ == "__main__":
    main()
