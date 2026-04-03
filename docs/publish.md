# Publish To GitHub

## Important Rule

Do not publish your day-to-day working repository directly if it has ever contained:

- personal names
- personal email addresses
- local filesystem paths
- private resume filenames
- private git history

Even if the current files look clean, `.git` history may still leak private information.

## Recommended Safe Workflow

1. Keep your local working repository as the editable source of truth.
2. Run the sanitized export script from the working repository root:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\prepare_sanitized_export.ps1
```

3. Optionally provide extra privacy patterns during export:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\prepare_sanitized_export.ps1 `
  -AdditionalForbiddenRegex "candidate-name","github-handle","school-domain"
```

4. The script creates:
   - a clean export directory next to the working repository
   - a zip package of that export
   - a basic release manifest
5. Inspect the export manually before publishing.
6. Initialize a brand-new git repository inside the export directory.
7. Publish the export directory, not the original working copy.

## What The Export Script Removes Or Avoids

- `.git`
- common local caches
- compiled Python cache files
- direct carry-over of working-repo history

It also scans the export for common privacy risks such as:

- absolute Windows paths
- `file://` references
- common personal email domains
- local working-directory markers

## Manual Verification Before Publishing

Inside the export directory, run a quick scan:

```powershell
rg -n --hidden `
  -g '!**/docs/publish.md' `
  -g '!**/scripts/prepare_sanitized_export.ps1' `
  -S "file://|[A-Za-z]:\\\\Users\\\\|@gmail\\.com|@qq\\.com|@163\\.com|@edu\\.cn|mywork/" .
```

If you still have project-specific private markers, scan for them as well before publishing.

## GitHub CLI Publishing

After you enter the sanitized export directory:

```powershell
gh auth login
git init
git add .
git commit -m "Initial public release"
gh repo create <repo-name> --public --source . --remote origin --push
```

## Manual Git Alternative

```powershell
git init
git add .
git commit -m "Initial public release"
git remote add origin git@github.com:<user>/<repo-name>.git
git branch -M main
git push -u origin main
```

## Suggested Repo Name

- `multi-agent-interview-framework`
- `resume-guided-interview-simulator`
- `agent-interview-prep-framework`

## Recommendation

If you are unsure whether the working repository is clean enough, treat it as unsafe and publish only the sanitized export.
