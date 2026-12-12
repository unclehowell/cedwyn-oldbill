# Changelog

## 2026-12-12 — Public hold

- Replaced the public Old Bill working page with a neutral, non-indexable holding page.
- Removed the generated public working schedule and its associated generator, template and export artifacts from the current source branch.
- Disabled the legacy builder so it cannot regenerate the withdrawn page.
- Retained the separate ticket-source index and current-costs CSV; neither is linked from the holding page.
- Added a regression test and GitHub Actions workflow for the public-hold state.
- This is a source-branch change only. No merge, production build, deployment, DNS change, route change or Git-history rewrite was performed.
