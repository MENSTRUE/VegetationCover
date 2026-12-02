# Backend Agent Rules
- Inherit repository-root AGENTS.md. Preserve `app/` architecture.
- Use V3 StrongUNet source and registry; never download another model implicitly.
- Do not alter class mapping or 0..1 RGB preprocessing without checkpoint compatibility tests.
- Never silently fall back to random weights or hardcoded predictions.
- Document error contracts and run pytest and real checkpoint smoke tests before claiming inference works.
