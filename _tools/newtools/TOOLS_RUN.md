# Daily tools run: 2 new free tools a day on instrumentationblog.in/tools/

Set up by Santaji on 2026-12-03. Changed to 2 tools a day on 2026-12-26. Runs every day, fully unattended. Never ask questions, never wait
for approval: build, check and publish. Quality over count: a wrong engineering value is worse than
one tool fewer. Work from `_tools/newtools/` unless a step says otherwise.

## Rules for every tool page

* Visible text: never an em or en dash, and **no hyphens between words** (write "O Ring", "AC3",
  "non contact", "2 wire"). Slugs, CSS, JS and URLs may use hyphens. `daily_build.py` refuses a
  page that breaks this and prints the offending words.
* `title` 65 characters or fewer, main keyword first. `desc` 160 or fewer, contains the keyword.
* Every number, table row and formula comes from a source you opened in this run (standard,
  manufacturer data, Engineering ToolBox, NIST, IAPWS, ASME/IEC/ISA summaries). Name the standard
  in the text. Do not invent data. If you cannot verify a data table, choose a smaller scope you can
  verify, or skip the tool.
* The tool must be genuinely useful: inputs or a picker, an instant result, a "How this result was
  found" steps box, and a searchable or highlighted table where it is a chart. Preset example
  buttons are welcome.
* `how`: 400 to 800 words, short paragraphs, a table, an `ibuc-fbox` formula box where a formula
  exists, a worked example that the tool reproduces exactly, and an `ibuc-key` tip. Link 2 or more
  related pages that already exist: tools under `site/tools/` or the hub list in
  `site/tools/index.html`, and calculators (`https://www.instrumentationblog.in/calculators/...`
  only if the URL appears in `site/tools/index.html` or another file in the repo).
* `faq`: 5 real questions people search, short factual answers.
* `ymal`: `(slug, title)` of the most related blog article. The slug must be in `blog_slugs.tsv`.
* `test`: a JavaScript expression that returns true only when the page's default state shows the
  worked example's correct answer (for example the output element's text equals the expected
  value). `check_pages.py` runs it.
* Look and structure: copy the pattern of `daily/logic-gates-truth-table.py` (reference) and the
  tools in `tools_more.py`, `tools_elec.py`, `tools_logic.py`. Reuse the existing classes
  (`ibuc-field`, `ibuc-out`, `ibuc-o main`, `ibuc-steps-box`, `ibuc-tw` + `ibuc-t` tables,
  `ibuc-fbox`, `ibuc-key`, `tl-row`, `tl-btn`, `tl-small`). Prefix every new CSS class and element
  id with a short tool prefix. Plain ES5 style JS in an IIFE, no external libraries, no network.
* Never touch other sections' pages, the WordPress site, the ads or the menus.
* **Never run `build.py`** (legacy; it would overwrite pages). Only `daily_build.py`.

## Steps

1. Pull main. Refresh the blog slug list: dispatch `slugs-dump.yml`
   (`env -u GH_TOKEN gh api -X POST repos/santajigade/instrumentationblog-howitworks/actions/workflows/slugs-dump.yml/dispatches -f ref=main`),
   wait about 60 s until `gh run list -w slugs-dump.yml -L 1` shows completed, then pull again.
   If it fails, use the existing `blog_slugs.tsv`.
2. Open `queue.csv`. Today's tools are the first 2 rows with status `todo` (the queue is already
   in section rotation order). Read each row's notes. Check the slug does not already exist under
   `site/tools/` or in `site/tools/index.html`.
3. For each tool: research with WebSearch and WebFetch, then write `daily/<slug>.py` defining `T`
   with keys: sec, slug, short, title, desc, h1, intro, pills, test, css, tool, how, faq, ymal, js.
   For practice tests: 15 questions, 4 options each, one correct answer with a one line
   explanation, every answer checked against a source; show the score and explanations after
   submit. For fault finders: symptom picker, then likely causes in order with checks and fixes.
4. Correctness gate for anything that calculates: compute at least 3 reference cases
   independently in Python (typical, small, large) and compare with published values; make the
   worked example one of them and assert it in `test`. Fix until they agree.
5. Build and check:
   `python3 daily_build.py daily/<a>.py daily/<b>.py` then
   `python3 check_pages.py daily/<a>.py daily/<b>.py`. Every line must be OK.
   Open every screenshot in `/tmp/toolcheck/` with the Read tool (desktop and 390 px): nothing
   clipped, overlapping or cut off, tables scroll inside `ibuc-tw`. Fix and rebuild.
   (Dropdowns look unstyled in the screenshots because the site CSS is blocked offline; that is
   expected.)
6. If a tool cannot pass after real effort: do not publish it. Set its row to
   `skip YYYY-MM-DD <short reason>` and build the next `todo` row instead, so 2 tools still go
   live when possible.
7. In `queue.csv` set the published rows to status `published` and date today (India time).
   `git add site/tools _tools/newtools` and commit "Tools <date>: <slug>, <slug>" with the
   session attribution lines, `git pull --rebase`, push to main. The push runs `deploy.yml`
   (FTP upload of `site/`). Wait for it and confirm conclusion success
   (`env -u GH_TOKEN gh run list -w deploy.yml -L 1`); if it failed, re run it once
   (`gh run rerun <id> --failed`).
8. One short SendUserMessage to Santaji, no dashes: the 2 tool names with their live URLs
   (`https://www.instrumentationblog.in/tools/<sec>/<slug>/`), any skipped tool and why, and how
   many `todo` rows remain. When fewer than 9 remain, add one line proposing 9 new tool ideas
   (checked against every slug in `site/tools/index.html`) and ask him to reply "add" to queue
   them; do not add them yourself.
