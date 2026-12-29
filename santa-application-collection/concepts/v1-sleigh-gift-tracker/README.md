# v1: sleigh + gift-tracker (Node2Shell) + Application Collection shelf

Frozen copy of the first Santa Application Collection film (51 s), stored 2026-12-04 before the cookie-baking idea.

- `index.html` and `santa-application-collection-1080p.mp4`: the built film and its render.
- `build_santa.py`: its generator. It imports `shared/lib` through `parents[3]`, which assumes it sits in `concepts/build/`; to rebuild from here, copy it back there (or change the path depth).
- `BRIEF.md`: brief and version log (v1 to v10) at the time.
- Reusable art now lives in `shared/lib/svg/`; this copy uses the library as it was on 2026-12-04.
