<div align="center">

# Luka Homepage

### A warm, minimal, responsive homepage template for researchers, students, builders, and creators.

[中文说明](README.zh-CN.md) · [Live Demo](https://wzsyyh.github.io/luka-homepage-template/) · [Use This Template](https://github.com/wzsyyh/luka-homepage-template/generate)

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Live-c2714f?style=flat-square)](https://wzsyyh.github.io/luka-homepage-template/)
[![Template Ready](https://img.shields.io/badge/Template-Ready-3d3929?style=flat-square)](https://github.com/wzsyyh/luka-homepage-template/generate)
[![Stack](https://img.shields.io/badge/Stack-HTML%20%7C%20CSS%20%7C%20JS-e28a67?style=flat-square)](https://github.com/wzsyyh/luka-homepage-template)
[![License](https://img.shields.io/badge/License-MIT-8c8577?style=flat-square)](./LICENSE.md)

</div>

`Luka Homepage` is a standalone template version extracted from my own personal homepage. It is designed to feel warm, clean, and academic without adding any build tooling or framework overhead.

## Why This Template

- Minimal but not plain: clean typography, warm colors, and balanced spacing.
- Academic-ready layout: built for homepage content, not generic portfolio blocks.
- Static by default: deploy directly to GitHub Pages with zero build steps.
- Optional blog: write posts in markdown, with code highlighting and math.
- Easy to fork: replace a few text blocks and assets, then publish.
- Mobile-friendly: desktop and phone layouts are already tuned.

## What You Get

| Section | Included |
| --- | --- |
| Personal intro | `About Me`, avatar, tagline, social links, highlighted note, CV button |
| Academic timeline | `Education`, `Experience` (older entries fold behind a "Show more" button) |
| Showcase | `Projects` cards with live GitHub star counts, `Publications` with venue badges, `Awards` |
| Navigation | Sidebar section nav that follows your scroll position, top bar with Blog / CV links |
| Blog (optional) | Post list and article pages generated from markdown, with code highlighting and math |
| UX details | Dark mode toggle, smooth entrance animation, responsive layout |
| Replaceable assets | Avatar, institution logo, favicon, CV link |

## Quick Start

### 1. Create your own copy

Use GitHub's [Use This Template](https://github.com/wzsyyh/luka-homepage-template/generate) button, or copy this folder into a new repository.

Suggested repository names:

- `luka-homepage`
- `luka-homepage-template`
- `luka-academic-homepage`

### 2. Customize the content

You will mainly edit:

- `index.html` for all main content
- `assets/css/theme-luka.css` for colors, fonts, spacing, and layout (the variables at the top control the palette)
- `assets/img/avatar.svg` for the profile image
- `assets/img/institution.svg` for school or lab branding
- `_blog/posts/*.md` for blog posts, if you keep the blog

### 3. Replace your assets

- Avatar: replace `assets/img/avatar.svg` with your own `png`, `jpg`, or `svg`
- Institution logo: replace `assets/img/institution.svg`
- Favicon: replace `assets/img/favicon.svg`
- Resume: put your PDF in `assets/cv/` and update the two CV links in `index.html` (top bar and `Download my CV` button)

### 4. Deploy to GitHub Pages

1. Open repository `Settings`
2. Go to `Pages`
3. Choose `Deploy from a branch`
4. Select `main` and `/ (root)`
5. Save and wait for deployment

## Blog (Optional)

The blog is a set of static pages generated from markdown, so GitHub Pages still serves the site without any build step.

1. Edit the settings at the top of `_blog/build.py` (your name, page language, optional site address and CV path).
2. Add a markdown file to `_blog/posts/`. The file name becomes the address: `_blog/posts/my-post.md` is published at `/blog/my-post/`.

   ```yaml
   ---
   title: My Post
   date: 2026-03-01
   tags: [notes]
   description: One line shown in the post list.
   ---
   ```

3. Rebuild and commit the generated `blog/` folder:

   ```bash
   pip install markdown pymdown-extensions pyyaml   # once
   python3 _blog/build.py
   ```

Not needed? Delete `blog/` and `_blog/`, then remove the two `blog/` links from `index.html` (top bar and sidebar icon).

## Project Structure

```text
.
├── index.html
├── README.md
├── README.zh-CN.md
├── LICENSE.md
├── assets
│   ├── css
│   │   ├── theme-luka.css
│   │   └── blog.css
│   ├── cv
│   ├── img
│   └── js
│       ├── theme.js
│       └── scale.fix.js
├── _blog              # optional blog: markdown sources + build script
│   ├── build.py
│   └── posts
└── blog               # generated pages, do not edit by hand
```

## Design Notes

- The left sidebar stays top-aligned, matching the original personal homepage layout, and carries a section nav on desktop.
- Serif headings over a sans-serif body; the accent color is reserved for links, badges, and buttons.
- The visual language is intentionally warm and understated rather than highly decorative.
- The template keeps just enough structure for academic use while remaining easy to personalize.

## Attribution

The footer includes two lines by default:

1. Your own site copyright
2. `Luka Homepage Template by Yuheng Yang`

If you want to preserve template attribution, keep the second line.

## License

This template includes its own `LICENSE.md`, so you can publish it as an independent repository immediately.
