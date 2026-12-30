# Hotlinked image replacement

Source list: _imgfix/ext_images.json (496 outside images in 446 posts, dumped 30 Dec 2026).
Rule from Santaji: replace diagrams, charts, circuits and screenshots with our own drawings; keep plain product photos and free stock photos unchanged.

Pipeline: draw in /home/claude/imgfix (ib_draw.py, circ.py), build manifest with mk.py, run workflow imgfix-swap.yml with batch=<folder>.
swap.py uploads the WebP, replaces src, alt, title and caption in post content and Elementor data, then purges.

Done: 125 images (day 1, 30 Dec: batches pilot, day1-e, day1-b1, day1-b2).
Done: 126 more (day 2, 30 Dec: day2-c1, day2-c2, day2-c3). Total redrawn and swapped: 251.
Kept unchanged by decision: 245 outside images in 224 posts (product photos, plain photos, free stock). Rescan 30 Dec confirms 0 redraw items still hotlinked.
Work complete.
Also check for credit text outside figcaption (e.g. span.sym-credit) after each batch.

Credit check 30 Dec (credcheck.py, 224 posts): 8 credit boxes under our new images in 5 posts replaced with our captions (batch fix-cred). Recheck: 0 left. Credits under the 245 kept outside images stay.

Coverage fixes 30 Dec 2026 (Search Console exports):
- downloads/.htaccess: PDFs now indexable; xlsx/xls/docx/doc keep X-Robots-Tag noindex (backup .htaccess.bak-20261230).
- Root .htaccess: "IB 404 redirects" block, 21 RedirectMatch 301 for old 404 slugs (backup .htaccess.bak-20261230). Verified live.
- _fix/ilink.py: 20 internal links to 9 "crawled, not indexed" posts (log _fix/ilink-log.csv).
