## Summary

What changed, and which part of the skill does it improve?

## Evidence

- [ ] Factual claims are supported by a standard, upstream documentation, or a reproducible test.
- [ ] New or changed file paths are written relative to the skill root.
- [ ] CSS/HTML examples are valid and accessible.
- [ ] Catalog changes were made through `scripts/refresh_catalog.py` or include updated metadata and checksum.

## Validation

```text
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
python3 scripts/query_catalog.py --stats
```

Paste the relevant output here.

## Skill impact

- [ ] Changes agent behavior in `SKILL.md`.
- [ ] Changes a reference playbook.
- [ ] Changes a template or worked example.
- [ ] Changes tooling, tests, or the catalog.

## Changelog

- [ ] `CHANGELOG.md` updated for user-visible changes.
