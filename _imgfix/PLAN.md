# Hotlinked image replacement

Source list: _imgfix/ext_images.json (496 outside images in 446 posts, dumped 30 Dec 2026).
Rule from Santaji: replace diagrams, charts, circuits and screenshots with our own drawings; keep plain product photos and free stock photos unchanged.

Pipeline: draw in /home/claude/imgfix (ib_draw.py, circ.py), build manifest with mk.py, run workflow imgfix-swap.yml with batch=<folder>.
swap.py uploads the WebP, replaces src, alt, title and caption in post content and Elementor data, then purges.

Done: 125 images (day 1, 30 Dec: batches pilot, day1-e, day1-b1, day1-b2).
Left: 371 by class {'diagram?': 116, 'photo?': 126, 'photo': 52, 'free_stock': 77}. Next: review 'diagram?' and 'photo?' items, skip product photos and free stock.
Also check for credit text outside figcaption (e.g. span.sym-credit) after each batch.
