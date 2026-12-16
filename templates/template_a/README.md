# Template A (weekly Instagram carousels)

Standard since 2026-12-10 (Alexandra: "make it the format as part of Template A"): **the end slide shows the app
inside a tilted phone** on the right, with the logo + name, "Your resource for family fun and local things to do
with kids!", "Filter by town, ages, day and cost.", the COMMENT "OUT" button and the web address on the left.
First used on the Sun Dec 13 week-ahead post (Dropbox `Instagram slides\week_ahead_dec13`, Metricool 463227090).

Files here (keep; unlike `ig/` folders they are not deleted after posting):
- `build_template_a_week_ahead.py`: week-ahead builder (cover, 3 event slides, phone end slide). Copy it into a
  new `ig/<folder>/`, edit the `ev` list, the cover date range and the header comment, then run it there.
- `render_slides.js`: renders `deck.html` to slide-1..5.png (`NODE_PATH=$(npm root -g) node render_slides.js`);
  prints an overflow array, which must be all false.
- `logo_white.png`: the white Marin logo.
- `app_screenshot.js`: retakes `app_home.png` for each post, showing the app as it looks on the posting day.
  From the repo root: `python3 -m http.server 8765 &` then
  `NODE_PATH=$(npm root -g) node templates/template_a/app_screenshot.js ig/<folder> YYYY-MM-DD`, then stop the server.
  It uses a fake signed-in user and blocks Supabase/analytics, so it never writes to production. Use the posting
  day (or the first day the post covers), and look at the result: retake on another date if a red ALERT banner or
  a "Happening now" pill shows near the top.

The desktop builder `build_template_a_4x5.py` (Dropbox) makes the same end slide since 2026-12-15.
