<!-- ABOUTME: Append-only decision log for herb-properties-graph. -->
<!-- ABOUTME: Never edit a prior entry; correct it with a new one. -->

## 2026-12-10 · No E2E command is declared

AGENTS.md declares only the `Test command:`; it carries no `E2E command:`
line, so `main` is gated on the light test run alone. That is deliberate.

The repository holds a README, a LICENSE, AGENTS.md and one test module,
`tests/test_repo.py`. Those tests check the repository's own files (the
README title and description, the Apache 2.0 licence, the command lines in
AGENTS.md and the ABOUTME headers) with the standard library only. Nothing
here talks to a real service: there is no graph database, no browser, no
network client and no fixture data loaded from outside the checkout. With no
end-to-end, browser or integration tests to run, an E2E command would have
nothing to run, so none is declared (issue #2, closed as not applicable).

Revisit this when the graph itself lands. The first test that loads herbs,
properties, compounds or regions into a real Relate or graph database
instance belongs behind an `E2E command:` line, kept out of the Test command,
and failing loudly when that instance is missing.
