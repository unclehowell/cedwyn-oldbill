# Old Bill — public hold

The Old Bill public route is on hold. The former working page has been withdrawn from this source branch and replaced with a neutral, non-indexable holding page. The private working model is not part of this repository's current source tree.

## Source and publication

- Repository: `unclehowell/cedwyn-oldbill`, branch `main`.
- Public route: `https://bucklerfamily.estate/oldbill/`.
- The central `unclehowell/bucklerfamily-estate` build assembles this repository's `public/` directory.
- Changes on a feature branch do not affect the live website. Merging this repository alone does not prove production publication; the central build and live route must be checked separately.
- No production deployment, DNS change, route change or history rewrite is part of this branch.

## Retained material

The current branch retains the separate public ticket-source index and dated current-costs CSV. They are not linked from the holding page. Review them independently before any future reactivation of this app.

## Safety checks

Run:

```sh
python3 -m unittest discover -s tests
```

The legacy public damages generator and its associated public working artifacts have been removed from the current branch. Do not recreate or re-publish them from this repository.
