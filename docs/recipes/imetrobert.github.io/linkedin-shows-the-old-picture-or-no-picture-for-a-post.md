<!-- Recipe from imetrobert/imetrobert.github.io docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert.github.io (Blog and personal site www.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert.github.io (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## LinkedIn shows the old picture or no picture for a post
1. Check the image opens: the post's `og:image` address (in the page source, or `blog/og/<post file name>.jpg`).
   If it is missing, run `python3 scripts/og_image.py blog/og/<post>.jpg "MONTH YEAR"` (or ask free Claude for the file to upload).
2. Paste the exact link (tags included) into linkedin.com/post-inspector and tap Inspect, twice if needed.
3. Still old? Change the image address in the post and `blog/posts/latest.html` (if it is the newest issue) from `.jpg` or
   `.jpg?v=N` to `.jpg?v=N+1`, all three tags (og:image, twitter:image, JSON-LD image). Inspect again.
4. Already-posted comments or Featured items: delete and re-add the link.
