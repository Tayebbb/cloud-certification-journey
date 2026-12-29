---
title: My Roadmap
---

# My 93-Day Certification Roadmap

**My study window:** 29 December 2026 – 31 March 2027 (`Asia/Dhaka`, 93 consecutive calendar days)  
**My planned pace:** Up to 10 hours a week, reduced to 6 hours during university assessment weeks. If I miss a day, I won't double the next day's workload.

## My Certification Plan

1. **Primary Target — HashiCorp Certified: Terraform Associate (004)**
   - **Target exam date:** March 26, 2027 (alternate: March 28, cutoff: March 31)
   - **Why it's my priority:** With local providers, I can repeat state and import exercises while keeping costs low.
2. **Conditional Target — Google Cloud Associate Cloud Engineer (ACE)**
   - **Conditional exam date:** February 18, 2027 (alternate: February 20, cutoff: February 23)
   - **My condition:** I'll prepare for ACE first (Weeks 1–8), but **I'll take the exam only if I meet my practical sandbox and exam-readiness requirements**. If I don't meet them, I'll defer ACE and use the remaining time for Terraform Associate (004).

## What I Need to Achieve Before Each Exam

These are the goals I've set for myself; meeting them doesn't guarantee a passing exam result.

- **Both exams:** I need to complete two fresh, disjoint timed practice sets each **≥ 80%**, every exam domain **≥ 70% pooled**, all errors explained from primary documentation, and zero unresolved security mistakes.
- **ACE practical gate:** I need an actual private sandbox deployment, verified authorized and denied requests, log-based diagnosis, rollback, and clean teardown without hints, plus clear justification of VM, GKE, networking, and storage alternatives. A paper simulation cannot clear a live gate.
- **Terraform practical gate:** I need a clean local build, idempotent no-change `terraform plan`, safe drift and `import` explanation, module change, and verified `terraform destroy`.

## My Weekly Goals (14 Blocks)

| Week | Starts (Tue) | Primary Track | What I Aim to Finish |
|---|---|---|---|
| 1 | 2026-12-29 | ACE (G1, G4) | 11-part self-diagnostic completed privately, one access comparison, foundational setup checks |
| 2 | 2027-01-05 | ACE (G2, G3) | Two subnet CIDR ranges, one compute comparison, one broken deployment diagnosed |
| 3 | 2027-01-12 | ACE (G2, G4) | Five storage decisions, two passing API tests, caller/runtime identity matrix |
| 4 | 2027-01-19 | ACE (G1–G4) | Denied and authorized calls, two log filters, rollback test, zero orphan inventory |
| 5 | 2027-01-26 | ACE (G2–G4) | Restore drill, failing CI test, 30-case midpoint review ≥ 70% (or defer booking) |
| 6 | 2027-02-02 | ACE (G1–G4) | Full first timed mock, exam guide inventory, one documented correction per miss |
| 7 | 2027-02-09 | ACE (G1–G4) | Unaided recovery drill, second timed mock, recorded Go/Defer decision (Feb 12) |
| 8 | 2027-02-16 | ACE (Exam/Close) | Conditional sitting (Feb 18) or explicit deferral, cleanup, retrospective |
| 9 | 2027-02-23 | Terraform (T1–T4) | Full local lifecycle (`init`/`plan`/`apply`/`destroy`) and clean repeat plan |
| 10 | 2027-03-02 | Terraform (T5–T7) | Reusable module, imported object, drift comparison, safe `moved`/rename |
| 11 | 2027-03-09 | Terraform (T8, All) | HCP Terraform workflow, validated cloud draft, clean reproduction, first timed mock |
| 12 | 2027-03-16 | Terraform (All) | Second timed mock, zero unexpected resource replacement, recorded Go/Defer decision (Mar 20) |
| 13 | 2027-03-23 | Terraform (Exam) | Primary sitting (Mar 26) or deferral, plus full evidence audit |
| 14 | 2027-03-30 | Closeout | Reconciled pending work and final partial-week closeout by March 31 |

## My Planned Practice Project

I plan to build one demo application (*BebshaX order summary*, using synthetic data) to connect both tracks:

1. **Jan 12–18 (G2/G4):** Local FastAPI service, deterministic fixtures, unit tests, non-root container build.
2. **Jan 19–25 (G1–G4):** Disposable private deployment, IAM least-privilege verification, structured logging, rollback, and teardown.
3. **Jan 26–Feb 15 (G2–G4):** Local CI check workflow, failure/recovery drills, and operational telemetry.
4. **Feb 23–Mar 22 (T1–T8):** Modular Terraform configurations (local + validated cloud draft), state operations, drift/import drills, and HCP Terraform governance concepts.

## My Journal Schedule

- **Daily (07:00 Asia/Dhaka):** A daily note on that day's topic, or a short marker on rest days.
- **Every 3rd calendar day (starting Dec 31, 2026 — 31 articles total):** An article connecting three days of topics around one question.
- **Every Sunday (starting Jan 3, 2027 — 13 reports + Mar 31 closeout):** My weekly review of study topics and completed labs.
