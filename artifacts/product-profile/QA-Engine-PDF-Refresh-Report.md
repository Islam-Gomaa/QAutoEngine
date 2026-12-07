# QA Engine PDF screenshot refresh: report

7 December 2026. **Result: stopped, as the brief requires. No newer genuine screenshots exist for the three screens, so nothing was replaced and the PDFs were not rebuilt.**

## Screenshots replaced

None.

## Screenshots that could not be updated, and why

| Screen in the PDFs | Asset used | Proven source | Newer genuine capture available? |
|---|---|---|---|
| Dashboard (p.2, both editions) | `assets/screens/hero-dashboard.png` | `docs/screenshots/02-dashboard.png`, captured 12 Nov 2026. The asset is that file cropped to 1440 × 959 with a one-pixel offset; the pixels are identical. | **No** |
| Test Cases (p.14, both editions) | `assets/screens/test-cases.png` | `docs/screenshots/05-test-cases.png`, captured 12 Nov 2026. The asset is that file cropped to 1440 × 779 with a one-pixel offset; the pixels are identical. | **No** |
| Run Details (p.15, both editions) | `assets/screens/run-detail.png` | `docs/screenshots/06-run-detail-web.png`, captured 12 Nov 2026. The asset is that file unchanged; the pixels are identical. | **No** |

The 7 December file dates on these assets record when they were cropped for the profile, not when they were captured.

### How the search was done

Every PNG, JPG and WebP file in the repository newer than the 12 November captures was listed. Build folders and `node_modules` were skipped, and so was `previous-edition/`, which holds copies of the same assets. The genuine QA Engine captures from December are:

- `docs/screenshots/m12/`: requirements, requirement coverage and execution plans (1 Dec)
- `docs/screenshots/m14/`: workers, and a plan's usable workers (2 Dec)
- `docs/screenshots/m16/`: QA workflows (3 Dec)
- `docs/screenshots/m17/`: quality reviews (QC) (3 Dec)

None of them shows the Dashboard, the Test Cases list or the Test Execution run details. The closest candidate, `m17/08-qc-executor.png`, is the Quality Review page of a run, not the Run Details page. Using it as "Run Details" would misrepresent the screen.

Excluded:

- `docs/screenshots/jeddah-lpr/`: another organization's application, not QA Engine.
- `legacy-prototype/target/surefire-reports/*.png`: test-report icons, not product screens.

## PDFs rebuilt

None. Both PDFs from revision 2 remain the current deliverables, unchanged:

- `QA-Engine-Product-Profile.pdf`
- `QA-Engine-Product-Profile-AR-EN.pdf`

## Pages visually inspected

None in this task, because no page changed. Pages 2, 14 and 15 of both editions were inspected during revision 2. They show the 12 November captures cropped correctly, with no clipping.

## Files changed

Only this report was added. No screenshot asset, HTML source, build script, PDF or file outside `artifacts/product-profile/` was modified. No application, Docker container or service was started. No Git command was run.

## What is needed to complete the refresh

Three new genuine captures, taken from the current product UI on a reference application with sample data:

1. **Dashboard**: the home page, showing the current navigation (Requirements, Execution Plans, QA Workflows, Quality Reviews).
2. **Test Cases**: the test case list.
3. **Run Details**: Test Execution, then a run's details page. Ideally choose a run that shows passed, failed and blocked results, because the caption describes blocked actions refused by the safety checks.

Save them as `artifacts/product-profile/assets/screens/hero-dashboard.png`, `test-cases.png` and `run-detail.png`, each 1440 px wide; any height works, because the layout crops from the top. Then run `sh artifacts/product-profile/source/build-pdfs.sh`. No change to the HTML is needed, because the file names stay the same. Both editions will then contain the new screenshots.
