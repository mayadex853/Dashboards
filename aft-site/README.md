# Actor's Fast Track — cinematic redesign (static site)

Pages: `index.html` (home), `programs/`, `events/`, `about/` (replaces `/how-can-i-become-an-actor/`).
Navigation is cut from 11 links to 3 (Programs, Events, About) plus one persistent **Book a Free Call** button.

```bash
python3 build.py          # regenerates every page from build.py
```

## Poster art
Credits live in `build.py` (`TV`, `FILM`, `GAMES`, `STAGE`). A credit shows a real poster if
`img/posters/<slug>.jpg` exists; otherwise it gets a designed title card, so the wall never has holes.
To upgrade a card, drop a ~500x750 JPG named after the slug and re-run `python3 build.py`.

Posters in `img/posters/` were pulled from public Wikipedia/Wikimedia pages (key art / season covers) and the
HD Music Now poster library. Replace with studio-supplied or licensed art before launch if you want zero risk.

## Booking
Every "Book a Free Call" button points at the existing GoHighLevel calendar
(`https://api.leadconnectorhq.com/widget/groups/aft`). Change `BOOK` at the top of `build.py` to swap it.
