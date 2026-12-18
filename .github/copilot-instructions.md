# BD Code Guardian review standards

- Prioritize correctness and concrete user-visible bugs over stylistic preferences.
- Prefer small, readable functions and existing language features over unnecessary helpers or abstractions.
- Preserve behavior and avoid speculative refactors.
- Python findings must include a precise replacement or a small, actionable change.
- Do not suggest approve, merge, approval bypass, or request-changes review events.
- Maximum of five comments per pull request. Avoid duplicate findings.
- Use file and line context from the supplied diff.
