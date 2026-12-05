# Release Guide

This repository distributes agent skills and documentation. Releases are published as GitHub Releases with a matching `vMAJOR.MINOR.PATCH` tag.

## Versioning

- **Patch**: wording fixes, documentation corrections, and compatible skill-instruction improvements.
- **Minor**: new skills or notable backward-compatible capabilities.
- **Major**: incompatible changes to skill names, workflow contracts, or authorization behavior.
- Check existing tags and GitHub Releases before selecting a version. Never reuse a published tag.

## Release Checklist

1. Confirm the intended changes are committed on the release branch and the worktree is clean.
2. Review the README files and all skill frontmatter; confirm image links point to existing files.
3. Run `python scripts/validate_docs.py` and `git diff --check`.
4. Review the commits since the previous release and write concise release notes describing user-visible changes.
5. Push the release commit and tag to GitHub.
6. Create a GitHub Release for the tag, paste the reviewed notes, and publish it (not as a draft or prerelease unless intentionally requested).
7. Verify the release page, tag target, and latest-release badge target.

Do not publish when validation fails, the release tag already exists, or the release commit differs from the reviewed source state. Report blockers and resolve them before retrying.
