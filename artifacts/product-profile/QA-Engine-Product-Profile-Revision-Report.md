# QA Engine Product Profile: Revision Report

Revision 2, 7 December 2026. Covers `QA-Engine-Product-Profile.pdf` (English) and `QA-Engine-Product-Profile-AR-EN.pdf` (Arabic-English). Both are 17 pages, A4 landscape.

## Files

| File | Role |
|---|---|
| `QA-Engine-Product-Profile.pdf` | English edition (final) |
| `QA-Engine-Product-Profile-AR-EN.pdf` | Arabic-English edition (final) |
| `source/profile.html` | Editable source of the English edition |
| `source/profile-ar-en.template.html` | Editable source of the bilingual edition |
| `source/build-ar-en.py` | Draws the Arabic lifecycle diagram and writes `source/profile-ar-en.html` from the template |
| `source/build-pdfs.sh` | Rebuilds both PDFs (headless Google Chrome) and both Markdown files |
| `source/export-markdown.py` | Writes the Markdown companions from the HTML, so the two cannot drift apart |
| `QA-Engine-Product-Profile.md`, `QA-Engine-Product-Profile-AR-EN.md` | Plain-text companions, generated from the HTML |
| `assets/screens/cover-workflow.png` | New cover image, cropped from a genuine 3 December screenshot |
| `assets/diagrams/lifecycle.svg`, `lifecycle-ar.svg` | Lifecycle diagram, with customer-facing labels |
| `previous-edition/` | Untouched copy of the first edition: PDF, Markdown, HTML sources, build script and diagrams |

To rebuild after an edit: `sh source/build-pdfs.sh`.

## 1. Main content changes

- **Product first.** The profile now explains what QA Engine does and why it matters before saying anything about how it is built. The architecture page was removed, and with it every internal component name: Playwright, PostgreSQL, mutual TLS, the worker gateway, the control plane, the evidence store and Docker Compose. Where a technical fact matters to a customer, it is now said in customer terms: "execution agents with an enrolled, revocable identity", "controlled outbound access", "containerized services your team hosts", "verified on Chromium".
- **A clear identity.** A new cover headline, *Quality assurance driven by Operations Research, with your team in control*, and four cover pillars: Operations Research, Deterministic engine, Optional AI and Human governance. The same four foundations open the approach page (p.4) and get a full page of their own (p.11).
- **New page, "Who decides what" (p.4).** A three-layer diagram: your QA team on top, optional AI as a dashed middle layer that can only suggest, and the core of Operations Research plus deterministic rules underneath.
- **New page, "What makes QA Engine different" (p.11).** The four foundations, each with what it means for the customer, plus a four-row comparison with the common approach. It closes with the formal optional-AI statement.
- **New page, "Enterprise considerations" (p.16).** It separates eight facts that are in place today from six business decisions that are not yet made (see section 10).
- **Product status made measurable (p.17).** Status counts, recounted from this edition (see section 8), shown next to the roadmap and the evaluation offer.
- **Business value (p.12)** gains two outcomes tied to the identity, "Better use of testing time" (Operations Research) and "Predictable outcomes" (deterministic rules), and keeps the statement that the size of the benefit is best measured in an evaluation. No ROI, performance figures or customer references were added.

## 2. Structural changes

| Page | Revision 2 | Previous edition |
|---|---|---|
| 1 | Cover: OR-driven positioning, four pillars, December screenshot | Cover: "hybrid autonomous" positioning, 12 November dashboard |
| 2 | Product overview, with eight facts at a glance | Executive overview |
| 3 | The QA challenge | Same, reworded |
| 4 | Our approach: four foundations, three principles, decision layers | Approach: lifecycle diagram and four principles |
| 5 | Core capabilities: ten lifecycle capabilities, each with its status mix | (new) |
| 6 | The QA lifecycle: diagram and human checkpoints | "How it works" ten-step diagram (merged here) |
| 7 | Understand the application: discovery and functional inventory | Part of capabilities 1 of 3 |
| 8 | Intelligent test design: techniques, sources of expected results, test asset | Capabilities 1 of 3 plus intelligent test design |
| 9 | Test planning and execution, led by Operations Research | Capabilities 3 of 3 plus autonomous execution |
| 10 | Quality assurance and evidence: quality gate, human review, evidence and QC | Capabilities 2 of 3 plus part of 3 of 3 |
| 11 | What makes QA Engine different | (new) |
| 12 | Business value | Same, two outcomes changed |
| 13 | Use cases | Same, reworded |
| 14 to 15 | Product screens (2 pages) | Same count; screens redistributed |
| 16 | Enterprise considerations | (new; replaces the architecture page) |
| 17 | Product status, roadmap and next steps | Roadmap and next steps |

The how-it-works and architecture diagrams are no longer placed in either edition. Their files are kept in `assets/diagrams/` and are still generated, unchanged.

## 3. English corrections

The English was already clean; changes were made for tone and audience, not for errors.

- Engineering wording replaced with customer wording: "crawl" → "discovery"; "isolated workers" → "controlled runs" and "execution agents"; "DOM" → "page snapshot"; "hashed" → "fingerprinted"; "egress proxy" → "controlled outbound access"; "Implemented" → "Validation pending" (see section 8).
- Overstated or ambiguous phrases tightened: "Risk-weighted optimal selection" → "Risk-weighted test selection, solved exactly", with a separate note explaining that "Optimal" is shown only when it is proven; "proof when it is the shortest" → "a stated lower bound".
- Headings rewritten to say what the reader gains: "Ten steps, four human checkpoints" → "Nine stages, with people at every decision point"; "A test asset you can trust and audit" → "Results you can trust, review and trace".
- One heading that left a single word on its own line was rebalanced (p.3).

## 4. Arabic corrections

Every corrected item listed in the brief was checked across the template and the generated page:

| Previous | Revision 2 |
|---|---|
| الإصدار المخصص للتقييم المؤسس | الإصدار المخصّص للتقييم المؤسسي (the previous template already had this; checked on the cover) |
| الذاكء الاصطناعي | Does not occur; the term is الذكاء الاصطناعي throughout |
| نواة حتمية وذكاء اصطناعي اختياري | Replaced by the foundation names المحرك الحتمي and الذكاء الاصطناعي الاختياري, plus the layer heading الجوهر: بحوث العمليات وقواعد حتمية |
| فئات مستمدة من القيود المصرَّح بها فقط | فئات تكافؤ مستمدة من القيود المحددة صراحةً |
| لا إرسال للنماذج | يُحظر إرسال النماذج أو تنفيذ عمليات الكتابة (used where it describes the actual restriction: read-only and validation-only runs) |
| خروج شبكي مضبوط | اتصال خارجي مضبوط (Controlled Egress) |

Other Arabic changes:

- The whole Arabic text was rewritten to match the new English edition, not patched line by line. It aims for natural Modern Standard Arabic rather than a literal translation.
- "Governance by default" became حوكمة مدمجة منذ البداية, because حوكمة افتراضية could be read as "virtual governance".
- "PRINCIPLE" labels became مبدأ.
- Status chips are now in Arabic (متاح، بانتظار التحقق، قيد التطوير، مخطط له), with their English equivalents given once in the legend on p.5.
- Technique names in the test-design table are now Arabic first, with the English name beneath.
- A display fix: in English sub-labels inside the right-to-left layout, the comma was rendering in the wrong place (for example "ROADMAP AND NEXT STEPS ,PRODUCT STATUS"). English labels are now isolated left-to-right.

## 5. Terminology

The glossary from the brief is applied consistently:

| English | Arabic used |
|---|---|
| Test Case | حالة اختبار |
| Test Design | تصميم الاختبارات |
| Functional Inventory | حصر الوظائف |
| Traceability | قابلية التتبع |
| Quality Gate | بوابة الجودة |
| Independent QC | مراجعة جودة مستقلة |
| Safety controls (the former "Safety Gate") | ضوابط الأمان (the English edition now says "safety checks") |
| Execution Plan | خطة التنفيذ |
| Evidence | الأدلة |
| Operations Research | بحوث العمليات |
| Deterministic Engine | المحرك الحتمي |
| Optional AI | الذكاء الاصطناعي الاختياري |
| Controlled Egress | اتصال خارجي مضبوط (Controlled Egress) |
| Workers / execution agents | وكلاء التنفيذ |

Product role names (Viewer, Tester, QA Lead, Project Admin, Organization Admin), screen names and evidence-source labels (Observed, Inferred, Confirmed, Unknown) stay in English in both editions, because that is what the product's screens show.

## 6. Positioning changes

- **Before:** "the hybrid autonomous quality assurance platform", with AI described in one sentence under "Deterministic core, optional AI".
- **After:** an Operations Research-driven, deterministic QA platform with optional AI and human governance. "Autonomous" was dropped from the headline because the product deliberately requires human approval at four points, and "hybrid" did not explain what was being combined.
- The phrase "AI-assisted QA" does not appear. AI is never presented as the engine of the product.

## 7. Operations Research, deterministic and optional-AI positioning: checked against the code

| Claim in the profile | Evidence in the repository |
|---|---|
| Test selection is solved exactly as an optimization problem | `qa-core/.../planning/TestSelector.java`: a weighted set-cover integer program solved by branch and bound |
| "Optimal" is shown only when proven; otherwise the plan says how close it is | `TestSelector`: OPTIMAL is reported only when the search finished; a node limit bounds the work and the result says so. The genuine screenshot on p.14 shows "Optimal" and "Best possible within the constraints" |
| The schedule reports a lower bound | `Scheduler.java`: serial schedule-generation scheme with a lower bound on the makespan |
| The same inputs always give the same plan; plans can be replayed | `planning/package-info.java`: "The same input always gives the same plan"; plan snapshot replay (Verified in the previous edition) |
| Verdicts and failure classes come from fixed rules (8 classes) | `ScriptRunner` and `FailureClass.java`, which has 8 values |
| AI is off unless configured; when off, features use deterministic rules | `platform/ai/AiGateway.java`: "Off unless a provider and its key are configured; when off, every feature that could use a model falls back to its deterministic rules and says so" |
| AI only suggests extra test cases, checked against discovery, and never approves | `AiTestDesignAdvisor.java`: runs only when the gateway is enabled; scripts not grounded in discovery are dropped; nothing runs until a person approves |
| The model sees structure, not data; calls and cost are recorded; prompts are not stored | `AiGateway` and `AiTestDesignAdvisor` documentation; the `ai_call` table |

I did not claim mathematical optimality in general. The profile says a plan is optimal only when the search has proven it, which is exactly what the product does.

The optional-AI statement appears on p.11 in both editions. In English: *QA Engine can operate independently of AI. AI-assisted test design can be enabled where it adds value or disabled entirely, while the platform's core operations remain powered by Operations Research and deterministic logic.*

## 8. Product maturity claims checked

**The reported figures (32 Verified, 13 Implemented, 3 In development, 7 Planned) do not describe distinct capabilities.** They are the 55 status chips in the previous edition: 45 in the capability cards plus 10 in the technique table. That count includes duplicates:

- Equivalence partitioning (In development) and state transitions (Planned) appeared both as card rows and as table rows.
- The card row "Rule-based design across pages, fields, lists and navigation" (Verified) is the same thing as six Verified rows in the technique table.

Revision 2 lists each feature once. Recounted automatically from pages 7 to 10 of the new HTML: **31 Available, 13 Validation pending, 2 In development, 6 Planned (52 features).** The bilingual edition was checked against the English edition page by page: every feature row, table row and capability tile carries the same status in both.

**No feature changed status.** Only the customer-facing names changed:

| Revision 2 label | Previous label | Meaning (unchanged) |
|---|---|---|
| Available | Verified | Built, covered by automated tests and demonstrated end to end on the running platform |
| Validation pending | Implemented | Built and covered by automated tests; end-to-end validation pending |
| In development | In development | Being completed and verified now |
| Planned | Planned | On the roadmap; not available |

Each status was spot-checked against `ROADMAP_STATUS.md`, `docs/architecture/CURRENT_CAPABILITIES_AUDIT.md` and `docs/PILOT-READINESS.md`. I did not re-run any tests; the statuses come from the previous edition's classification.

Points a Product Owner should know:

- Optional AI-assisted suggestions stay **Validation pending**. The capabilities audit records that the AI provider has never been called against the real API, because no key was available.
- The safety check that blocks approval stays **In development**. `CaseQuality.java` already contains it (decision D-E, 6 December 2026), but this revision did not verify it end to end, so the status was not raised.
- Browser support is stated as **verified on Chromium only**; Firefox has not been measured.
- Production readiness is **not claimed**. The pre-pilot gate is open: the independent penetration test and the independent review of the safety controls are not done. Testing so far has used reference applications over HTTP. Page 16 says this plainly.
- Removed from the roadmap column because they were never status-labeled capabilities: "Richer reporting and run history" and "Continuous learning and adaptive execution". "Independent security assessment before production pilots" moved from the roadmap to p.16, where it is presented as a precondition rather than a feature.

## 9. Screenshots

All screenshots are genuine captures from `docs/screenshots/` of QA Engine's reference applications with sample data. Nothing was fabricated or retouched; crops only remove surrounding page area. The application stack was not running (Docker was stopped) and was not started, so no new captures were taken.

| Screen | Source and date | Decision |
|---|---|---|
| Cover: QA Workflows | `m16/02-workflow-completed.png`, 3 Dec | **New.** Replaces the 12 November dashboard on the cover. It shows the current navigation and the orchestrated lifecycle. |
| Dashboard (p.2) | `02-dashboard.png`, **12 Nov** | **Kept; flagged.** No newer dashboard capture exists. Its sidebar predates Requirements, Execution Plans, QA Workflows and Quality Reviews. Recapture before external distribution. |
| Test cases (p.14) | `05-test-cases.png`, **12 Nov** | **Kept; flagged** for the same reason. It was previously stretched with a crop that hid columns; it now shows full width. |
| Run details (p.15) | `06-run-detail-web.png`, **12 Nov** | **Kept; flagged.** It is the only capture of blocked actions refused by the safety checks. Previously cropped at the right edge; now full width. |
| Execution plan (p.14) | `m12` set, 1 Dec | Kept. Moved from the planning page to the screens page, where it fits at a readable size. |
| Requirement coverage (p.14) | `m12/08`, 1 Dec | Kept. Now shown at full width; previously cropped. |
| Quality review evidence (p.15) | `m17`, 3 Dec | Kept. |
| Workers (p.15) | `m14/11`, 2 Dec | Kept. Captioned as "execution agents". |

Not used: `docs/screenshots/jeddah-lpr/`. It shows a third-party organization's application and branding, and is not a QA Engine screen.

## 10. Gaps that need a Product Owner decision

1. **Recapture three screens.** The dashboard, the test case list and the run details all date from 12 November. Recapturing them needs the stack running, which this task was not allowed to start.
2. **Confirm the headline positioning.** "Quality assurance driven by Operations Research, with your team in control" replaces "The hybrid autonomous quality assurance platform".
3. **Enterprise items marked "to be confirmed"** are business decisions, not product features: single sign-on and identity providers, hosting models beyond self-hosted containers, service levels and support, certifications and compliance, backup and disaster-recovery commitments, and licensing and pricing.
4. **Pre-pilot gate.** p.16 says that a penetration test and an independent review are required before production pilots and are still open. Update that page when the gate status changes.
5. **Raise statuses when the evidence exists:**
   - Optional AI suggestions, after a real provider call is validated.
   - The blocking safety check, after it is verified end to end.
   - The 13 Validation pending features, as their end-to-end validation completes.
6. **Contact details.** The call to action still says "Contact your QA Engine representative". No contact name, email or website was added.
7. **Distribution.** Both editions are labeled "Enterprise evaluation edition, December 2026". Decide whether that label stays for external use.

## 11. Quality checks performed

- Every page of both final PDFs (17 + 17) was rendered to images and inspected, first page by page and then again as contact sheets after the final build. Checks covered clipping, overflow, spacing, alignment, page numbers, screenshot crops, Arabic shaping, right-to-left order, punctuation in mixed Arabic and English text, and glyph coverage. Two Arabic pages were also inspected at three times magnification.
- An automated layout check, run in the browser, reports any element that extends past the content area of its page. It reports nothing for either edition.
- Automated comparison: identical status labels, page by page, across both editions; the counts 31, 13, 2 and 6 are confirmed.
- Text scan of both sources: none of the removed internal terms, none of the Arabic errors from the brief, and no ROI, certification or guarantee wording.

## 12. Scope

The only changes are under `artifacts/product-profile/`. No application code, configuration, database, migration or infrastructure was touched. Nothing was deployed or started. No Git command that changes state was run: nothing was staged, committed, stashed, reset or cleaned. `artifacts/` was already untracked when the task began, so the first edition is preserved in `previous-edition/`.
