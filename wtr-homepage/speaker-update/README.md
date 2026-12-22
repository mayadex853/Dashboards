# /speaker (built as /speaker-update)

Live at wrecktheroom.com/speaker since 2026-12-22 (Kajabi landing page 2152501181, theme 2168760856).
The previous design moved to /speaker-2026 (page 2151556391, hidden from search engines).

Redesign of wrecktheroom.com/speaker from Manny Wolfe's notes, staged on a hidden page for review.

- `page.html`, `page.css`, `page.js`: sources. `python3 build.py` writes `speaker-update.js` (Kajabi loader) and `preview.html`.
- `img/`: hero (Stages concrete-wall photo, desktop and phone crops), reel thumbnail (real stage photo), portrait, credit logos. `IMG_SHA` pins the commit the loader reads images from.
- Kajabi: a Code block holds `<div id="spu-mount"></div><script src="https://cdn.jsdelivr.net/gh/mayadex853/Dashboards@<SHA>/wtr-homepage/speaker-update/speaker-update.js"></script>`.
  The page's Two Step section holds the "Book Jody to Speak" form (2149142005); the script moves it into the booking section.
