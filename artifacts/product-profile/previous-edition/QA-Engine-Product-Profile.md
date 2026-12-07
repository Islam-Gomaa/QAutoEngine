# QA Engine

## The hybrid autonomous quality assurance platform

*Product profile · Enterprise evaluation edition · December 2026*

QA Engine explores your applications, designs and manages tests, runs them under strict safety controls and backs every result with evidence. Your QA team stays in control of every decision.

**Explore**: read-only discovery · **Design**: evidence-based cases · **Govern**: people approve · **Prove**: evidence per step

![QA Engine dashboard](assets/screens/hero-dashboard.png)

---

## Capability maturity labels

Every capability in this profile carries one of four labels. Statuses are as of December 2026.

| Label | Meaning |
|---|---|
| **Verified** | Built, covered by automated tests and demonstrated end to end on the running platform |
| **Implemented** | Built and covered by automated tests; end-to-end validation pending |
| **In development** | Being completed and verified now |
| **Planned** | On the roadmap and not available yet |

---

## 1. Executive overview

### One governed lifecycle, from exploration to evidence

QA Engine is a quality assurance platform for enterprise web applications and REST APIs. It connects work that is usually spread across separate tools: understanding the system, designing tests, managing and reviewing them, planning and running them, and proving the outcome.

**Who it serves.** QA Directors, Test Automation Managers, Heads of Engineering and CTOs responsible for the quality of complex business applications.

**The problem it addresses.** Test design that depends on a few people, weak traceability, automation that cannot be trusted or audited, and quality status that is hard to see.

**Core value proposition.** The platform does the systematic work: it explores, inventories, designs, plans, runs and records. People make the decisions that need judgment: they answer questions, approve cases and plans, and accept results. Each conclusion carries its source, each change is versioned, and each result has its evidence.

| At a glance | |
|---|---|
| Targets today | Web applications (Chromium) and REST APIs |
| Execution modes | Read-only and validation-only |
| Human control | Case, plan and QC approval by role |
| Languages analyzed | English and Arabic interfaces |
| Deployment | Containerized services you host |
| AI | Optional and advisory; never decides a result |

---

## 2. The enterprise QA challenge

### Quality work is fragmented, and its results are hard to trust

As business platforms grow, QA becomes slower, harder to see and more dependent on a few people. Six problems come up again and again.

| # | Challenge | What it costs | QA Engine's response |
|---|---|---|---|
| 01 | **Fragmented workflows** | Discovery, test design, execution and reporting live in different tools and spreadsheets, and the links between them get lost | One lifecycle, from exploration to reports, on one shared record |
| 02 | **Manual test design** | Cases are written by hand, unevenly and slowly. Coverage depends on who wrote them | Cases designed from what was observed, using named techniques |
| 03 | **Difficult maintenance** | Cases go stale as the application changes, and duplicates build up unnoticed | Versioned cases, rediscovery without duplicates, and duplicate reporting |
| 04 | **Limited traceability** | It is hard to show which requirement or function a test covers, and whether it passed | Links from cases to functions and requirements, with coverage reports |
| 05 | **Complex regression** | Choosing what to run within a time window is guesswork, and runs are hard to reproduce | Risk-weighted plans that can be replayed, run on isolated workers |
| 06 | **Limited quality visibility** | Leaders see pass rates, but not the evidence behind them or how reliable they are | Evidence for every step, independent QC, dashboards and reports |

---

## 3. The QA Engine approach

### A unified QA lifecycle, with people at the decision points

QA Engine connects application intelligence, test management, execution and evidence in a single loop. The platform proposes, and your team decides. Each cycle builds on the coverage, results and history of the one before.

![QA lifecycle](assets/diagrams/lifecycle.svg)

| Phase | Stages |
|---|---|
| **Understand** | 01 Explore (read-only crawl) · 02 Analyze (functional inventory) |
| **Design and govern** | 03 Design (technique-based cases) · 04 Manage (versioned, traceable) · 05 Quality gate (checks and questions) · 06 Review (people approve) |
| **Execute and prove** | 07 Plan (risk-optimized) · 08 Execute (isolated workers) · 09 Prove (evidence, QC, reports) |

Human checkpoints: case approval, plan approval and the QC decision. Coverage, results and history inform the next cycle.

**Principles**

- **Evidence before assertion.** Each expected result is marked as observed, inferred, unknown or confirmed by a person. Nothing is invented.
- **The platform proposes, people decide.** Cases, plans and QC outcomes need an explicit human approval. Nothing is approved automatically.
- **Safe by design.** A safety gate checks every action. Only approved hosts can be reached, and data-changing actions are refused.
- **Deterministic core, optional AI.** Verdicts and failure classes come from fixed rules. AI can only suggest, and only when you enable it.

---

## 4. Core capabilities: understand and design

### Know the application before testing it

#### 01 System Exploration

Signs in and explores the application in read-only mode. It records pages, states, links, forms, tables, dialogs and the transitions between them.

| Feature | Status |
|---|---|
| Authenticated exploration: password, OTP, TOTP, session | Verified |
| States tracked by page content, not only by URL | Verified |
| Tabs, accordions and in-page sections opened safely | Verified |
| Scoping by module and path | Verified |
| Modals opened by buttons; dependent fields | Planned |

#### 02 Functional Analysis

Turns what was observed into a functional inventory of pages, actions, fields and navigation, then measures which functions approved tests cover.

| Feature | Status |
|---|---|
| Functional inventory and functional coverage | Verified |
| Control identification: name, source, context, locator | Implemented |
| Purpose classification for English and Arabic interfaces | Implemented |
| Field constraints read exactly as written in the markup | Implemented |
| Business workflow and knowledge model | Planned |

#### 03 Intelligent Test Design

Designs test cases from discovery evidence using named techniques. Each step records its basis, and where the evidence is silent, it raises a question.

| Feature | Status |
|---|---|
| Rule-based design across pages, fields, lists and navigation | Verified |
| Structured steps, objectives, preconditions, test data | Implemented |
| Equivalence partitioning from stated constraints | In development |
| Optional AI-assisted suggestions, grounded in discovery | Implemented |
| State-transition testing | Planned |

---

## 5. Core capabilities: manage and govern

### A test asset you can trust and audit

#### 04 Test Case Management

Manual and automated cases in one repository. Versions cannot be changed, each has a content hash, and every case has a clear lifecycle from draft to ready.

| Feature | Status |
|---|---|
| Lifecycle: draft, pending review, ready, rejected, deprecated | Verified |
| Immutable versions; editing returns a case to review | Verified |
| Requirements, traceability links and coverage report | Verified |
| Suites, filters by technique, source, priority, status | Verified |
| Requirements import and derived draft requirements | Planned |

#### 05 Quality Gate

Checks each case against a written quality standard before review: vague wording, missing data, traceability, possible duplicates and safety.

| Feature | Status |
|---|---|
| Approval blocked while an expected result is unknown | Verified |
| Readiness checks: open blocking questions, invalid scripts | Implemented |
| Quality report of 14 checks shown on every case | Implemented |
| Duplicate and redundancy report with coverage comparison | Implemented |
| Safety check that stops approval when it fails | In development |

#### 06 Human Review

People hold every decision that matters. The platform asks structured questions, records each answer as a new version and waits for approval.

| Feature | Status |
|---|---|
| Explicit approval of cases by role: tester and above | Verified |
| Plan approval and QC decision by a QA Lead | Verified |
| Clarification questions on results, data, preconditions, roles | Implemented |
| Answer scope from case up to application; deferral | Implemented |
| Bulk review, version comparison, guided consolidation | Planned |

> The quality gate never approves, rejects or edits a case. Only a person approves.

Roles: Viewer, Tester, QA Lead, Project Admin and Organization Admin. Every decision is recorded in the audit trail, with who made it and when.

---

## 6. Core capabilities: execute and prove

### Automation with proof attached

#### 07 Execution Planning

Chooses the approved tests that cover in-scope requirements by risk weight, within your time and worker limits, and explains each test it includes or leaves out.

| Feature | Status |
|---|---|
| Risk-weighted optimal selection, with the reason for each choice | Verified |
| Schedule across workers, with proof when it is the shortest | Verified |
| Hashed plan snapshot that can be replayed and checked | Verified |
| Out-of-date plans detected before they run | Verified |
| Duration estimates learned from measured runs | Implemented |

#### 08 Autonomous Execution

Approved cases run as scripts with real assertions on isolated workers. An orchestrated workflow carries each cycle from scope to summary.

| Feature | Status |
|---|---|
| Scripted web cases on Playwright with Chromium | Verified |
| REST API testing from the API contract | Verified |
| Orchestrated workflow: scope, plan, run, QC, summary | Verified |
| Parallel workers across environments | Verified |
| Data-changing runs; mobile applications | Planned |

#### 09 Evidence and Reporting

Every scripted step leaves evidence. An independent QC review checks the stored record before anyone relies on the result.

| Feature | Status |
|---|---|
| Screenshot per step; DOM for each step that did not pass | Verified |
| Redaction, hashing, retention; every view audited | Verified |
| Independent QC with separation from the executor | Verified |
| Dashboards, defects, HTML and Excel run reports | Verified |
| Rule-based failure classification (8 classes) | Implemented |

QA Engine currently runs in **read-only** mode, which navigates and observes, and **validation-only** mode, which fills fields to check client-side validation and never submits. Scenarios that create, update or delete data are designed and reviewed, not executed.

---

## 7. How QA Engine works

### Ten steps, four human checkpoints

The platform does the repeatable work. Your team makes the decisions that need context and accountability. A persisted workflow tracks each cycle, so you can follow every step, retry it and audit it.

![How QA Engine works](assets/diagrams/how-it-works.svg)

| Step | Who | Activity |
|---|---|---|
| 01 | Your team | Register the application and approve the target host |
| 02 | QA Engine | Explore read-only: pages, states, forms |
| 03 | QA Engine | Build the functional inventory |
| 04 | QA Engine | Design cases; ask where evidence is missing |
| 05 | Your team | Answer questions, review and approve cases |
| 06 | QA Engine | Compute a risk-weighted plan |
| 07 | Your team | Approve the execution plan |
| 08 | QA Engine | Execute on isolated workers, with evidence |
| 09 | Your team | Independent QC review and decision |
| 10 | QA Engine | Coverage, defects and reports |

Every browser action and API request passes the safety gate. Every case, plan and decision is versioned and audited.

- **Human checkpoints.** Approving the target host, approving cases, approving the plan and deciding the QC outcome. At each one, the workflow waits for a person.
- **Repeatable and safe to resume.** Workflow tasks are stored. A repeated task returns the same run rather than starting a new one. Every attempt and its verdict are kept.
- **Results kept separate from acceptance.** A finished job only means it is awaiting QC. Execution status and QC outcome are recorded and shown side by side, never one in place of the other.

---

## 8. Intelligent test design

### Test cases grounded in evidence, not guesses

| Technique | What is designed | Status |
|---|---|---|
| Page and navigation | Pages open; navigation and cross-module journeys | Verified |
| Required fields | Empty-value checks from required markers | Verified |
| Format validation | Email, URL, number, date and time inputs | Verified |
| Lists and data views | Search, filter, reset, sort, paging, tables | Verified |
| Access | Signed-out access; accessible names | Verified |
| Risky actions | Destructive and sensitive actions identified for review | Verified |
| Boundary values | Either side of each stated limit | Implemented |
| Equivalence classes | Classes from stated constraints only | In development |
| API scenarios | Contract, invalid input, limits, credentials, privilege, timing | Verified |
| State transitions | Workflow state models | Planned |

**Anatomy of a structured case** *(Implemented).* Each case has the content a reviewer needs to judge it, and that a worker needs to run it.

- **Objective**: what the case proves
- **Preconditions and test data**: stated, or asked for
- **Typed steps**: navigation, action, input, assertion, wait
- **Verification method**: URL, title, visibility, text, count, field validity
- **Final expected result**: measurable
- **Traceability**: function, requirement, technique, rule

**Where each expected result comes from**

| Basis | Meaning |
|---|---|
| Observed | Seen during exploration, with the state it was seen in |
| Inferred | Derived by a named rule, with what it read |
| Unknown | Not evident; blocks approval until answered |
| Confirmed | Answered by a person: who, when, which version |

**Clarification handling.** Questions cover expected results, test data, preconditions, roles and requirements. A question can block or only inform. An answer can apply to one case or to a page, function, module or the whole application. Related questions are offered for a person to confirm, never applied automatically.

> QA Engine never invents an expected result or a test value. Where the evidence is silent, it asks.

---

## 9. Autonomous execution

### Automation that stays inside the lines you draw

**From approved plan to result**

1. **Plan approved** by a QA Lead; jobs are queued.
2. **A worker claims a job**, identified by its enrolled certificate and its declared capabilities.
3. **Each step passes the safety gate** before the browser or API client acts.
4. **Assertions decide the verdict:** a pass needs every step to pass and at least one expectation to be met.
5. **Evidence is stored**, redacted and hashed, with a failure class assigned by fixed rules.
6. **Independent QC** checks the stored record; a QA Lead decides the outcome.

**Safety controls in force**

1. **Action gate.** Classifies every action and request. Uses risk vocabulary in English and Arabic.
2. **Approved hosts.** Enforced by the platform, the worker and the egress proxy together.
3. **No submissions.** Forms are never submitted, and write methods are refused.
4. **Worker identity.** Mutual TLS, certificate enrollment and revocation.
5. **Environment exclusivity.** One run per environment at a time.
6. **Credentials.** Encrypted at rest and kept out of logs and evidence.
7. **Bounded retries.** Infrastructure retries only, with every attempt kept.

![Worker registry](assets/screens/workers.png)

*Worker registry. Each worker is identified by its enrolled certificate and listed with its state, last heartbeat, capabilities and identity history.*

| | |
|---|---|
| **Available today** | Read-only and validation-only web runs, REST API testing, scripted assertions, parallel workers, orchestration, independent QC |
| **Future direction** | Governed data-changing runs, adaptive bounded retries, failure diagnosis, learning from execution, mobile |

---

## 10. Platform architecture

### A control plane, isolated execution and controlled egress

![Platform architecture](assets/diagrams/architecture.svg)

| Component | Responsibility |
|---|---|
| **QA teams** | Use the Dashboard in a web browser through an HTTPS edge proxy |
| **Platform service (control plane)** | Dashboard, REST API, roles and permissions. Holds applications and environments, discovery and inventory, test design and quality gate, cases and requirements, planning and optimization, orchestrated workflows, job queue and worker registry, independent QC, evidence and defects, reports and analytics. Enforces the safety policy, approved hosts, audit log and encrypted credentials |
| **PostgreSQL** | Versioned cases, runs, plans and the audit trail |
| **Evidence store** | Redacted screenshots, DOM snapshots and logs; hashed and retained |
| **Worker gateway** | Workers reach the platform only through it; mutual TLS, end to end |
| **Web workers** | Playwright with Chromium; exploration and scripted cases |
| **API workers** | REST, contract-driven scenarios |
| **Egress proxy** | Workers reach targets only through it; only approved hosts are reachable |
| **Optional AI provider** | Advisory test-design suggestions only. Off unless configured; never decides a verdict or approves a case |

- **Control plane.** A single platform service serves the Dashboard and the REST API. It holds the domain logic for design, planning, orchestration, QC and reporting, and enforces roles.
- **Isolated execution.** Workers run in separate containers. They reach the platform only through a mutual-TLS gateway, and never reach the database.
- **Controlled egress.** Workers reach targets only through an egress proxy that allows approved hosts and refuses everything else.
- **Deployment.** Delivered as containerized services that you host. The current packaging is Docker Compose.

---

## 11. The product

*Genuine product screens, captured against QA Engine's reference applications with sample data. Some views are cropped to the content area.*

### Execution, test management and coverage

![Run details](assets/screens/run-detail.png)

**Run details.** Passed, failed and blocked results, with blocked actions shown as refused by the safety gate. Includes a step log, defects, console and network findings, evidence, and HTML and Excel reports.

![Test cases](assets/screens/test-cases.png)

**Test case repository.** Manual and automated cases with source, suite, priority, lifecycle status, version and last result.

![Requirement coverage](assets/screens/requirement-coverage.png)

**Requirement coverage.** Shows which approved requirements have approved tests, and which pass. The counting rule is stated on screen.

### Planning, orchestration and independent QC

![Execution plan](assets/screens/execution-plan.png)

**Execution plan.** Risk weight covered, schedule length and proof that it is optimal, constraints, and a hashed snapshot. It waits for a QA Lead's approval.

![Independent QC](assets/screens/qc-evidence.png)

**Independent QC.** The worker's execution and the QC outcome side by side, with DOM snapshots and screenshots for each step.

![QA workflow](assets/screens/qa-workflow.png)

**Orchestrated QA workflow.** One cycle from scope to summary: plan, plan approval, run, execution, independent QC and summary. Each stage shows its role, attempts and result.

---

## 12. Enterprise business value

### What changes for your QA organization

QA Engine's value comes from structure, traceability and control. The outcomes below follow from how the platform works. Their effect in your environment is best measured during an evaluation on your own applications.

- **Better QA visibility.** One view of runs, results, defects and coverage, with the counting rules stated and evidence one click away.
- **Functional traceability.** Cases are linked to functions and requirements, so coverage gaps are visible and can be explained to stakeholders.
- **Reusable testing knowledge.** Discovery, confirmed answers and versioned cases are kept in the platform rather than in individual people's heads.
- **Structured test design.** Named techniques and one quality standard give cases the same structure, whoever reviews them.
- **Controlled automation.** Automation runs only what people approved, on hosts they approved, and is refused anything that would change data.
- **Evidence-based execution.** Results come with screenshots, DOM snapshots and logs that are hashed and retained, ready for audit and dispute.
- **Unified QA workflows.** One orchestrated cycle replaces hand-offs between tools, with roles, approvals and history built in.
- **Governance by default.** Roles, an audit trail, encrypted credentials and redacted evidence support enterprise oversight from day one.

---

## 13. Enterprise use cases

### Where QA Engine fits

| Use case | How QA Engine helps | Today |
|---|---|---|
| **Enterprise web applications** | Authenticated exploration and test design for portals and back-office systems, including Arabic and English interfaces | Read-only and validation-only coverage |
| **Multi-module business platforms** | Scope by module or path, keep an inventory for each module, and design cross-module journeys | Functional inventory and coverage for each module |
| **Regression testing** | Run approved suites again, or let the planner select by risk within a time window, on parallel workers | Plans that can be replayed, with checks for out-of-date plans |
| **Complex workflows** | Navigation across modules and journeys while signed in, with expected results confirmed by your experts | Workflows that submit data are designed for review; modeling them is planned |
| **Functional coverage management** | Know which functions and requirements have approved tests, which pass, and which still need clarification | Functional and requirement coverage reports |
| **Automation governance** | Bring automation under policy: approved hosts, role-based approvals, independent QC and an audit trail | Safety gate, mutual-TLS workers and controlled egress |

**API quality.** REST APIs are tested from their contract through the same safety gate, evidence and defect flow: schema and header conformance, invalid input, limits, missing or invalid credentials, privilege boundaries, safe-method handling and response time.

---

## 14. Roadmap and next steps

### Where QA Engine is today, and where it is going

**Available now (Verified)**

- Authenticated read-only exploration
- Functional inventory and coverage
- Rule-based test design and API scenarios
- Versioned cases, requirements, traceability
- Risk-weighted, reproducible execution plans
- Isolated workers and orchestrated workflows
- Evidence, independent QC, reports

**Implemented, and in development**

- Structured steps and full case design
- Quality gate with 14 checks
- Field-constraint analysis
- Duplicate and redundancy reporting
- Clarification lifecycle and answer scope
- Equivalence partitioning (in development)
- Safety check that blocks approval (in development)

**Planned**

- Requirements import and intake
- Review at scale: bulk review, version diff
- Richer reporting and run history
- Business workflow modeling and knowledge
- Continuous learning and adaptive execution
- Governed data-changing runs; mobile
- Independent security assessment before production pilots

### What you can evaluate in a demonstration

- Read-only exploration of a reference application
- Functional inventory and coverage
- Generated cases, their basis and questions
- Review and approval by role
- A risk-weighted plan and its replay
- A scripted run with step evidence
- Independent QC and the workflow timeline
- Dashboards, defects and reports

### Request a product demonstration

See QA Engine on a reference application, then plan a scoped, read-only evaluation on a test environment you choose and approve. Contact your QA Engine representative to arrange a session.

*Roadmap items show product direction, not commitments. Capability statuses are as of December 2026.*
