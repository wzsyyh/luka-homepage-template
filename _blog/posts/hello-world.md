---
title: Hello, World
date: 2026-01-10
tags: [meta]
description: How this blog works, and how to publish your first post.
---

This is a sample post. The blog is optional: it is a set of plain HTML pages generated from markdown files, so the site still deploys to GitHub Pages without any build step on the server.

## Writing a post

1. Create a markdown file in `_blog/posts/`. The file name becomes the address, so `_blog/posts/my-first-post.md` is published at `/blog/my-first-post/`.
2. Start the file with a small header:

    ```yaml
    ---
    title: My First Post
    date: 2026-03-01
    tags: [notes]
    description: One line shown in the post list.
    ---
    ```

3. Rebuild the pages and commit the result:

    ```bash
    pip install markdown pymdown-extensions pyyaml   # once
    python3 _blog/build.py
    ```

Everything under `blog/` is regenerated on each build, so always edit the markdown sources rather than the generated HTML.

## Making it yours

Open `_blog/build.py` and edit the settings at the top: your name, the page language, and optionally your site address and CV path.

To remove a post, delete its markdown file and build again. To remove the blog entirely, delete `blog/` and `_blog/`, then remove the two `blog/` links from `index.html`.
