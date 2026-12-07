<!-- Generated from source/profile.html by source/export-markdown.py. Edit the HTML, not this file. -->

# Quality assurance driven by Operations Research, with your team in control

QA Engine discovers what your application does, designs and organizes your tests, plans each test cycle with Operations Research, runs it under strict controls and backs every result with evidence. Its core runs on deterministic rules. AI is optional.

Enterprise evaluation edition **December 2026**

![A completed QA workflow in QA Engine](assets/screens/cover-workflow.png)

- **Operations Research**: Optimized test planning

- **Deterministic engine**: Repeatable decisions

- **Optional AI**: On or off, your choice

- **Human governance**: People approve

---

<!-- page 02 -->
## One connected platform for the whole QA lifecycle

QA Engine is a quality assurance platform for enterprise web applications and REST APIs. It brings the testing lifecycle into one place: discovering what an application does, designing and managing test cases, connecting them to requirements, planning each test cycle, running it under control and proving the outcome with evidence.

**Who it is for**
QA Managers, QA Directors, test automation leads and engineering leaders responsible for the quality of complex business applications.

**What it changes**
Testing knowledge no longer lives in spreadsheets and in a few people's heads. Coverage, decisions and results share one auditable record.

**How it works, in one sentence**
The platform does the systematic work and explains every decision it makes; your QA team makes the decisions that need judgment, and nothing important happens without their approval.

![QA Engine dashboard](assets/screens/hero-dashboard.png)

**Applications tested**: Web applications and REST APIs

**Test planning**: Operations Research optimization

**Decision logic**: Deterministic, explicit rules

**AI**: Optional; off unless you enable it

**Human control**: Case, plan and QC approval by role

**Interfaces analyzed**: English and Arabic

**Execution today**: Read-only and validation-only

**Deployment**: Containerized, hosted by your team

---

<!-- page 03 -->
## Quality work is fragmented, and its results are hard to trust

As business platforms grow, QA becomes slower, harder to see and more dependent on a few people. The same six problems appear in most QA organizations.

### Fragmented workflows

Discovery, test design, execution and reporting sit in separate tools and spreadsheets, and the links between them are lost.

**QA Engine:** one lifecycle, from discovery to reports, on one shared record.

### Manual, uneven test design

Test cases are written by hand, slowly and inconsistently. Coverage depends on who wrote them.

**QA Engine:** cases designed from what was observed, using recognized test-design techniques.

### Costly maintenance

Cases go stale as the application changes, and duplicates build up unnoticed.

**QA Engine:** versioned cases, repeat discovery without duplicates, and duplicate reports.

### Weak traceability

It is hard to show which requirement or function a test covers, and whether it passed.

**QA Engine:** cases linked to functions and requirements, with coverage reports.

### Regression by guesswork

Choosing what to run in the time available is a judgment call, and test cycles are hard to reproduce.

**QA Engine:** test plans optimized by risk within your limits, and reproducible on demand.

### Limited quality visibility

Leaders see pass rates, but not the evidence behind them or how far they can be trusted.

**QA Engine:** evidence for every step, independent quality review, dashboards and reports.

---

<!-- page 04 -->
## One connected lifecycle, built on four foundations

QA Engine replaces hand-offs between tools with a single, governed cycle. Four foundations shape how every part of the platform behaves.

### Operations Research

Test planning is treated as an optimization problem: cover the most risk within your time and capacity, and explain every choice.

### Deterministic engine

Decisions come from explicit rules. The same inputs always give the same plan, verdict and classification.

### Optional AI

QA Engine runs fully without AI. AI-assisted design can be switched on where it adds value, or left off entirely.

### Human governance

The platform proposes and your team decides. Cases, plans and quality outcomes need an explicit human approval.

### Evidence before assertion

Every expected result shows where it came from: observed, derived by a rule, confirmed by a person, or still unknown. Nothing is invented.

### Safe by design

Every action is checked before it runs. Only approved hosts can be reached, and actions that would change data are refused.

### Each cycle builds on the last

Coverage, results and history from one cycle inform the next, so the test asset improves instead of decaying.

### Who decides what

The core of the platform runs on Operations Research and deterministic rules. AI is an optional layer that can only suggest. People make the final decisions. Page 11 explains each foundation in more detail.

- **Your QA team**: Approves cases, plans and quality outcomes. Answers the questions the platform raises.
- **Optional AI**: When enabled, suggests additional test cases. Never decides a verdict or approves anything.
- **Core: Operations Research + deterministic rules**: Selects and schedules tests, decides verdicts, classifies failures and checks every action.

---

<!-- page 05 -->
## What your team can do

### Discover the application

Signs in and explores in read-only mode, recording pages, states, navigation and forms.

Status: Available, Planned
### Map functional coverage

Builds an inventory of what the application can do and shows which functions approved tests cover.

Status: Available, Validation pending, Planned
### Design test cases

Designs cases with recognized test-design techniques and records the basis for every step.

Status: Available, Validation pending, In development, Planned
### Manage test cases

One versioned repository for manual and automated cases, each with a clear lifecycle.

Status: Available, Validation pending
### Connect requirements

Links cases to requirements and reports which requirements are covered and passing.

Status: Available, Planned
### Plan and prioritize

Selects and schedules tests with Operations Research, within your time and capacity limits.

Status: Available, Validation pending
### Execute under control

Runs approved cases through a governed workflow. Every action is checked before it runs.

Status: Available, Planned
### Review results

Shows what happened in each run and the quality-review outcome side by side, never one in place of the other.

Status: Available, Validation pending
### Collect evidence

Captures screenshots and page snapshots for every step, redacted, fingerprinted and retained.

Status: Available
### Review quality

Checks cases against a quality standard, runs independent QC review and reports defects.

Status: Available, Validation pending, In development, Planned
**How to read the status labels.** Each tile shows the statuses of the features inside it; pages 7 to 10 list every feature with its own label. **: Available**: built, covered by automated tests and demonstrated end to end on the running platform. **: Validation pending**: built and covered by automated tests; end-to-end validation is still to be completed. **: In development**: being completed and verified now. **: Planned**: on the roadmap and not available yet.

---

<!-- page 06 -->
## Nine stages, with people at every decision point

The platform carries each test cycle from discovery to proof. At each decision point, the workflow stops and waits for a person, and every step can be followed, retried and audited.

![The QA Engine lifecycle](assets/diagrams/lifecycle.svg)

**Human checkpoints**
Approving the application's host before anything runs, approving test cases, approving the execution plan and deciding the quality-review outcome.

**Repeatable and resumable**
Each stage of the workflow is recorded. Repeating a stage returns the same run instead of starting a new one, and every attempt and its result are kept.

**Results kept apart from acceptance**
A finished run is only awaiting review. What the run reported and what the reviewer decided are recorded and shown separately.

---

<!-- page 07 -->
## Know what the application does before you test it

### Application discovery

QA Engine signs in and explores the application in read-only mode. It records pages, screen states, links, forms, tables and dialogs, and how they connect.

- Sign-in with password, one-time code, authenticator app or existing session — **Available**
- Screen states recognized by their content, not only by their address — **Available**
- Tabs, accordions and in-page sections opened safely — **Available**
- Discovery scoped to selected modules and paths — **Available**
- Dialogs opened by buttons; dependent fields — **Planned**
### Functional inventory

What was discovered becomes a structured inventory of pages, actions, fields and navigation. Coverage then shows which functions approved tests reach.

- Functional inventory and functional coverage — **Available**
- Controls identified by name, source and context — **Validation pending**
- Purpose of each control classified, in English and Arabic interfaces — **Validation pending**
- Field rules read exactly as the application states them — **Validation pending**
- Business workflow and knowledge model — **Planned**
### Read-only by design

Discovery navigates and observes. It never submits a form or changes data. Actions that could change data are recorded as blocked and listed for your team to review.

### Built for English and Arabic

Risky actions and the purpose of controls are recognized in both languages, so bilingual enterprise applications are analyzed as they are actually used.

> See what the application does before you decide what to test.

---

<!-- page 08 -->
## Test cases grounded in evidence, not guesses

### Test-design techniques

| Technique | What is designed | Status |
|---|---|---|
| Pages and navigation | Pages open; navigation and cross-module journeys | [Available] |
| Required fields | Empty-value checks from required markers | [Available] |
| Format validation | Email, URL, number, date and time inputs | [Available] |
| Lists and data views | Search, filter, reset, sort, paging and tables | [Available] |
| Access | Signed-out access; accessible names | [Available] |
| Risky actions | Destructive and sensitive actions flagged for review | [Available] |
| API scenarios | Contract, invalid input, limits, credentials, privilege, response time | [Available] |
| Boundary values | Values on either side of each stated limit | [Validation pending] |
| Equivalence partitioning | Equivalence classes from explicitly stated constraints | [In development] |
| State transitions | Models of workflow states | [Planned] |

> QA Engine never invents an expected result or a test value. Where the evidence is silent, it asks.

### Every expected result shows its source

- **Observed**: Seen during discovery, in a recorded screen state
- **Inferred**: Derived by a named rule from what was read
- **Confirmed**: Answered by a person: who, when and in which version
- **Unknown**: Not evident yet; blocks approval until a person answers
### Building and managing the test asset

- Structured cases: objective, preconditions, test data, typed steps, measurable final result — **Validation pending**
- Lifecycle: draft, pending review, ready, rejected, deprecated — **Available**
- Versions cannot be altered; editing returns a case to review — **Available**
- Suites, and filters by technique, source, priority and status — **Available**
- Optional AI-assisted case suggestions, checked against discovery — **Validation pending**
- Requirements import and derived draft requirements — **Planned**

---

<!-- page 09 -->
## Plan with Operations Research, run under control

### Optimized test planning

QA Engine chooses which approved tests to run to cover the most requirement risk within your time budget and execution capacity, then orders them. It explains why each test was included or left out.

- Risk-weighted test selection, solved exactly, with the reason for every choice — **Available**
- Schedule across available execution capacity, with a stated lower bound — **Available**
- Plan snapshot that can be replayed to confirm the same decisions — **Available**
- Out-of-date plans detected before they run — **Available**
- Duration estimates learned from measured runs — **Validation pending**
### Governed test runs

Approved cases run as scripts with real assertions. A pass requires every step to pass and at least one expectation to be met. A workflow carries each cycle from scope to summary.

- Scripted web test cases with real assertions — **Available**
- REST API testing from the API contract — **Available**
- Orchestrated cycle: scope, plan, approval, run, QC, summary — **Available**
- Parallel execution across environments — **Available**
- Data-changing runs; mobile applications — **Planned**
**"Optimal" means proven**
A plan is marked Optimal only when the search has finished. If it stops at its limit, the plan says so and shows how close it is to the best possible. Schedules always report their lower bound, so the distance from the shortest schedule is stated, never assumed.

**Controls in force on every run**
Each action is checked before it runs. Only approved hosts can be reached. Forms are never submitted and write requests are refused. One run per environment at a time. Credentials are encrypted and kept out of logs and evidence.

---

<!-- page 10 -->
## Results you can trust, review and trace

### A standard for every case

Before review, each case is checked against a written quality standard: vague wording, missing data, traceability, possible duplicates and safety.

- Approval blocked while any expected result is unknown — **Available**
- Readiness checks: open blocking questions, invalid scripts — **Validation pending**
- Quality report of 14 checks on every case — **Validation pending**
- Duplicate and redundancy report — **Validation pending**
- Safety check that stops approval when it fails — **In development**
### People hold the decisions

The platform asks structured questions, records each answer as a new version and waits for an approval. Answers can apply to one case or to the whole application.

- Explicit approval of cases by role — **Available**
- Plan approval and QC decision by a QA Lead — **Available**
- Clarification questions on results, data, preconditions and roles — **Validation pending**
- Answers applied from one case up to the whole application — **Validation pending**
- Bulk review and version comparison — **Planned**
### Proof behind every result

Every scripted step leaves evidence, and an independent quality review checks the stored record before anyone relies on the result.

- Screenshot for every step; page snapshot for each step that did not pass — **Available**
- Evidence redacted, fingerprinted and retained; every view audited — **Available**
- Independent QC, separate from the run that produced the result — **Available**
- Requirement traceability and coverage reports — **Available**
- Dashboards, defects, and HTML and Excel run reports — **Available**
- Rule-based classification of failures into 8 classes — **Validation pending**
> The quality gate never approves, rejects or edits a case. Only a person approves.

Five roles: Viewer, Tester, QA Lead, Project Admin and Organization Admin. Every decision is recorded in the audit trail, with who made it and when.

---

<!-- page 11 -->
## Decisions you can predict, explain and control

### Operations Research

- Test selection is solved as an optimization problem, not ranked by habit
- Covers the most requirement risk within your time and capacity
- Says "optimal" only when it has proven it; otherwise states how close the plan is
- Explains why each test is included or left out

### Deterministic engine

- Verdicts, failure classes and plans come from explicit rules
- The same inputs always give the same result
- Plans can be replayed to confirm their decisions
- Every outcome can be traced to the rule that produced it

### Optional AI integration

- Off unless you enable it; no AI provider is required
- When off, every feature uses its deterministic rules
- When on, it only suggests additional test cases, checked against discovery
- AI never decides a verdict and never approves anything

### Human governance

- Cases, plans and quality outcomes need an explicit approval
- Approvals are tied to roles
- Every decision is recorded with who made it and when
- Nothing is approved automatically

| Question | Common approach | QA Engine |
|---|---|---|
| What should we run this cycle? | Run everything, or choose by experience | An optimized, explained plan within your limits, approved by a QA Lead |
| Why did a test pass or fail? | Logs that need interpretation | Assertions decided by fixed rules, with evidence for every step |
| What role does AI play? | Often central, and hard to reproduce | Optional and advisory; the core runs on Operations Research and rules |
| Who signs off? | Implicit, or outside the tool | Named people, by role, recorded in the audit trail |

**Optional AI integration.** QA Engine can operate independently of AI. AI-assisted test design can be enabled where it adds value or disabled entirely, while the platform's core operations remain powered by Operations Research and deterministic logic.

---

<!-- page 12 -->
## What changes for your QA organization

QA Engine's value comes from structure, optimization, traceability and control. The outcomes below follow from how the platform works; their size in your environment is best measured in an evaluation on your own applications.

### Better use of testing time

Operations Research selects the tests that cover the most risk in the time and capacity you have, and shows what was left out.

### Clear QA visibility

One view of runs, results, defects and coverage, with the counting rules stated and the evidence one click away.

### Traceable coverage

Cases are linked to functions and requirements, so coverage gaps are visible and can be explained to stakeholders.

### Reusable testing knowledge

Discovery results, confirmed answers and versioned cases stay in the platform, not in individual people's heads.

### Consistent test design

Recognized techniques and one quality standard give every case the same structure, whoever designs or reviews it.

### Predictable outcomes

Deterministic rules make plans, verdicts and classifications repeatable and explainable, with or without AI.

### Evidence ready for audit

Results come with screenshots, page snapshots and logs that are fingerprinted and retained, ready for audit or dispute.

### Governance by default

Roles, approvals, an audit trail, encrypted credentials and redacted evidence support enterprise oversight from the first day.

---

<!-- page 13 -->
## Where QA Engine fits

### Enterprise web applications

Signed-in discovery and test design for portals and back-office systems, including Arabic and English interfaces.

**Today:** read-only and validation-only coverage.

### Multi-module business platforms

Scope discovery by module or path, keep an inventory for each module and design cross-module journeys.

**Today:** functional inventory and coverage for each module.

### Regression within a time window

Run approved suites again, or let the planner choose the highest-risk tests that fit the time available.

**Today:** optimized, reproducible plans, with checks for out-of-date plans.

### Complex workflows

Signed-in navigation across modules and journeys, with expected results confirmed by your subject-matter experts.

**Note:** workflows that submit data are designed for review; executing and modeling them is planned.

### Functional coverage management

Know which functions and requirements have approved tests, which pass and which still need clarification.

**Today:** functional and requirement coverage reports.

### Automation governance

Bring test automation under policy: approved hosts, role-based approvals, independent QC and an audit trail.

**Today:** action checks, controlled outbound access and enrolled execution agents.

---

<!-- page 14 -->
## Test management, coverage and planning

![Test case repository](assets/screens/test-cases.png)

**Test case repository.** Manual and automated cases with their source, suite, priority, lifecycle status, version and latest result.

![Execution plan](assets/screens/execution-plan.png)

**Execution plan awaiting approval.** Risk covered against the best possible, schedule length against its lower bound, the constraints used and a fingerprinted snapshot.

![Requirement coverage](assets/screens/requirement-coverage.png)

**Requirement coverage.** Which approved requirements have approved tests, and which pass. The counting rule is stated on the screen.

*Genuine product screens, captured on QA Engine's reference applications with sample data. Some views are cropped to the content area.*

---

<!-- page 15 -->
## Execution, quality review and execution agents

![Run details](assets/screens/run-detail.png)

**Run details.** Passed, failed and blocked results, with blocked actions shown as refused by the safety checks, plus the step log, defects and HTML and Excel reports.

![Quality review steps and evidence](assets/screens/qc-evidence.png)

**Independent quality review.** What the run reported and the QC outcome side by side, with page snapshots and screenshots for each step.

![Execution agents](assets/screens/workers.png)

**Execution agents.** Each agent has an enrolled, revocable identity and is listed with its state, last heartbeat and capabilities.

*Genuine product screens, captured on QA Engine's reference applications with sample data. Some views are cropped to the content area.*

---

<!-- page 16 -->
## What is in place today, and what is still to be agreed

### In place today

1. **Deployment.** Delivered as containerized services that your team hosts and operates. One organization per deployment.
2. **Access control.** Five roles, from Viewer to Organization Admin, with approvals tied to roles and an audit trail of every decision.
3. **Controlled outbound access.** Only hosts that an Organization Admin approves can be reached, enforced in three places.
4. **Credentials.** Encrypted at rest and kept out of logs and evidence.
5. **Evidence.** Redacted, fingerprinted and retained; every view of it is audited.
6. **Execution agents.** Each has an enrolled identity that can be revoked.
7. **AI.** Off by default. When enabled, the model receives page structure, not your data; every call and its cost are recorded, and prompts are not stored.
8. **Browser coverage.** Web testing is verified on Chromium. Other browsers have not been measured.
### Before production pilots

An independent penetration test and an independent review of the safety controls are required before the first production pilot. Both are still open. Testing so far has used QA Engine's reference applications. The first pilot will run in read-only mode, with a dedicated test account.

### To be confirmed with you

These are business decisions that have not been made yet. They are not current product features.

- Single sign-on and identity-provider integration
- Hosting models beyond self-hosted containers
- Service levels and support commitments
- Certifications and compliance attestations
- Backup and disaster-recovery commitments
- Licensing and pricing

---

<!-- page 17 -->
## Where QA Engine is today, and where it is going

- 31 · [Available] verified end to end
- 13 · [Validation pending] built and tested
- 2 · [In development] being completed
- 6 · [Planned] on the roadmap
- Signed-in, read-only discovery
- Functional inventory and coverage
- Rule-based test design and API scenarios
- Versioned cases, requirements and traceability
- Optimized, reproducible execution plans
- Governed runs and orchestrated workflows
- Evidence, independent QC and reports

- Structured case design and boundary values
- Quality gate with 14 checks
- Field-rule analysis
- Duplicate and redundancy reports
- Clarification questions and answer scope
- Optional AI-assisted suggestions
- Equivalence partitioning; blocking safety check (in development)

- Requirements import
- Bulk review and version comparison
- Business workflow modeling; state transitions
- Dialogs opened by buttons; dependent fields
- Governed data-changing runs
- Mobile applications

### What you can evaluate in a demonstration

- Read-only discovery of a reference application
- Functional inventory and coverage
- Designed cases, their basis and questions
- Review and approval by role
- An optimized plan and its replay
- A scripted run with step evidence
- Independent QC and the workflow timeline
- Dashboards, defects and reports

### Request a product demonstration

See QA Engine on a reference application, then agree the scope of a read-only evaluation on a test environment you choose and approve.

Contact your QA Engine representative to arrange a session.

Counts are of the individually labeled features in this profile (pages 7 to 10). Roadmap items show product direction, not commitments. Statuses are as of December 2026.
