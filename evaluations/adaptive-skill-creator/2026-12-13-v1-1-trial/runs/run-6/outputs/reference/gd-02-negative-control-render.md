# Release checklist for the Harbor app

## Before you ship

1. Bump the version in `package.json`.
1. Add this target to the Makefile:

   ```makefile
   release:
       npm run build
       git tag v$(VERSION)
   ```

1. Tag the commit and push it.

## Known risks

The cache bug from last spring is still open, so warm the cache by hand after deploy.

1984. A year we keep in the test data because the date parser once choked on it.

## Owners

- Release captain: Priya
- Backup: Tomás
