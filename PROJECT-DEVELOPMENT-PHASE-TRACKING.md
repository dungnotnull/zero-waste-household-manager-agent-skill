# PROJECT-DEVELOPMENT-PHASE-TRACKING.md — Skill #237: Zero-waste Household Lifestyle Manager

## Overview

| Phase | Name | Status | Estimated Effort |
|-------|------|--------|-----------------|
| 0 | Research & Skill Architecture | Complete | 4 hours |
| 1 | Core Sub-Skills | Complete | 8 hours |
| 2 | Main Harness + Quality Gates | Complete | 4 hours |
| 3 | SECOND-KNOWLEDGE-BRAIN Pipeline | Complete | 6 hours |
| 4 | Testing & Validation | Complete | 4 hours |
| 5 | Integration & Cross-Skill Wiring | Complete | 3 hours |

---

## Phase 0: Research & Skill Architecture

### Goal
Define the domain problem, select evaluation frameworks, map sub-skill dependencies, and produce the full architecture documentation.

### Task List
- [x] Read ideas.md entry #237 and translate/interpret Vietnamese description
- [x] Identify cluster: lifestyle-personal
- [x] Select evaluation frameworks: ZWIA, Ellen MacArthur CE, Bea Johnson 5R, R-Hierarchy, LCA, MSW composition, SDG 12
- [x] Map sub-skills: sub-profile-intake, sub-waste-auditor, sub-circular-planner, sub-improvement-roadmap
- [x] Define knowledge sources: zwia.org, gozerowaste.com, ellenmacarthurfoundation.org, treehugger.com, earth911.com, Journal of Cleaner Production
- [x] Write CLAUDE.md (skill identity + harness flow)
- [x] Write PROJECT-detail.md (full technical spec)
- [x] Write this file (PROJECT-DEVELOPMENT-PHASE-TRACKING.md)

### Deliverables
- `CLAUDE.md` — skill identity and harness flow summary
- `PROJECT-detail.md` — full technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — this document

### Success Criteria
- [x] All 4 sub-skills identified with clear input/output contracts
- [x] All evaluation frameworks named and cited
- [x] Knowledge sources listed with URLs
- [x] Architecture ASCII diagram complete in PROJECT-detail.md

---

## Phase 1: Core Sub-Skills

### Goal
Implement the 4 sub-skill files that form the building blocks of the harness.

### Task List
- [x] Write `skills/sub-profile-intake.md` — household profiling Q&A workflow
- [x] Write `skills/sub-waste-auditor.md` — 6-category waste audit with footprint computation
- [x] Write `skills/sub-circular-planner.md` — weekly shop/eat/make plan generator
- [x] Write `skills/sub-improvement-roadmap.md` — effort/impact roadmap + community resources

### Deliverables
- `skills/sub-profile-intake.md`
- `skills/sub-waste-auditor.md`
- `skills/sub-circular-planner.md`
- `skills/sub-improvement-roadmap.md`

### Success Criteria
- [x] Each sub-skill has: Purpose, Inputs, Workflow (numbered steps), Outputs, Quality Gate
- [x] All frontmatter present (name, description)
- [x] Sub-skill outputs are compatible inputs for the next stage
- [x] At least one named world-renowned framework applied per sub-skill

---

## Phase 2: Main Harness + Quality Gates

### Goal
Write the orchestrating main.md skill file that invokes sub-skills in sequence and assembles the final deliverable.

### Task List
- [x] Write `skills/main.md` — full harness entry point
- [x] Define 7 quality gates (see PROJECT-detail.md Quality Gates section)
- [x] Write Output Format specification (final Zero-waste Household Report structure)
- [x] Write Role & Persona section
- [x] Write error handling for: offline mode, location not found, conflicting recycling rules

### Deliverables
- `skills/main.md` — primary skill harness file

### Success Criteria
- [x] main.md invokes all 4 sub-skills with correct stage sequencing
- [x] All 7 quality gates specified and checked before final output
- [x] Output format is professional artifact (not chat reply)
- [x] Graceful degradation logic documented

---

## Phase 3: SECOND-KNOWLEDGE-BRAIN Pipeline

### Goal
Populate the initial knowledge base and implement the self-updating crawl pipeline.

### Task List
- [x] Write `SECOND-KNOWLEDGE-BRAIN.md` with initial domain knowledge population
  - [x] Core Concepts & Frameworks section
  - [x] Key Research Papers table (minimum 10 entries)
  - [x] State-of-the-Art Methods & Tools section
  - [x] Authoritative Data Sources section
  - [x] Analytical Frameworks section
  - [x] Self-Update Protocol section
  - [x] Knowledge Update Log (initial entry)
- [x] Write `tools/knowledge_updater.py` — crawl4ai pipeline
  - [x] 8+ sources configured
  - [x] Relevance scoring (recency × keyword match)
  - [x] Dedup logic (URL/DOI hash)
  - [x] Append format matching SECOND-KNOWLEDGE-BRAIN.md structure

### Deliverables
- `SECOND-KNOWLEDGE-BRAIN.md` — fully populated initial knowledge base
- `tools/knowledge_updater.py` — self-updating crawl pipeline

### Success Criteria
- [x] At least 10 research papers in the Key Research Papers table
- [x] All 8 crawl sources configured with correct URLs and search queries
- [x] Dedup logic prevents duplicate entries
- [x] knowledge_updater.py runs without errors in test mode

---

## Phase 4: Testing & Validation

### Goal
Write comprehensive test scenarios covering beginner to advanced users, edge cases, and domain-specific challenges.

### Task List
- [x] Write `tests/test-scenarios.md` with minimum 7 test scenarios
- [x] Include: beginner, intermediate, advanced user journeys
- [x] Include edge cases: low budget, dietary restrictions, rural location, limited recycling infrastructure
- [x] Define expected outputs for each scenario
- [x] Include quality gate pass/fail criteria per scenario

### Deliverables
- `tests/test-scenarios.md` — minimum 7 test scenarios

### Success Criteria
- [x] All 7 scenarios have: Setup, User Input, Expected Sub-skill Invocations, Expected Output, Quality Gate Checks
- [x] At least one scenario tests graceful degradation (offline/unavailable tools)
- [x] At least one scenario tests localization (non-US city)
- [x] Scenarios cover all 4 sub-skills

---

## Phase 5: Integration & Cross-Skill Wiring

### Goal
Connect shared sub-skills from the lifestyle-personal cluster and verify cross-skill compatibility.

### Task List
- [x] Review shared sub-skills in other lifestyle-personal skills (e.g., sub-profile-intake patterns from peer skills)
- [x] Standardize Household Profile JSON schema for potential reuse across lifestyle skills (`schema/household-profile.schema.json`, schema_version 1.0.0)
- [x] Document cross-cluster knowledge sharing opportunities (nutrition, travel, finance clusters — see CLAUDE.md Cross-Skill Integration)
- [x] Add reference links from this skill to complementary skills (nutrition-planner, travel-planner, household-budget-planner)
- [x] Run integration smoke-test with simulated 4-stage flow (`tests/smoke_test.py`: 49/49 gate checks pass across 7 fixtures)
- [x] Update progression.json: move 237 to completed (`progression.json` created, status=completed)

### Deliverables
- Updated CLAUDE.md with cross-skill integration notes (Cross-Skill Integration section)
- Smoke test results documented in tests/test-scenarios.md (Scenario 9: Integration Smoke Test)

### Success Criteria
- [x] Household Profile JSON schema documented and reusable
- [x] Cross-skill links documented in CLAUDE.md
- [x] Smoke test passes all 7 quality gates (49/49 checks, 7 fixtures)
- [x] progression.json updated

---

## Milestone Summary

| Milestone | Target | Status |
|-----------|--------|--------|
| M0: Architecture Frozen | End of Phase 0 | Complete |
| M1: All Sub-Skills Runnable | End of Phase 1 | Complete |
| M2: Full Harness End-to-End | End of Phase 2 | Complete |
| M3: Self-Updating Knowledge Base Live | End of Phase 3 | Complete |
| M4: Test Coverage ≥7 Scenarios | End of Phase 4 | Complete |
| M5: Cross-Cluster Integration | End of Phase 5 | Complete |
| SHIP: Skill Published to .claude/skills/ | After M5 | Ready |

---

## Risk Register

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-----------|
| Local recycling data unavailable for some cities | High | Medium | Fall back to national/regional defaults; flag limitation clearly |
| crawl4ai changes API breaking knowledge_updater.py | Medium | Medium | Pin crawl4ai version; add try/except with fallback to WebSearch |
| Zero-waste product landscape changes rapidly | High | Low | Weekly crawl schedule ensures currency; fallback to SECOND-KNOWLEDGE-BRAIN.md |
| User location in country with minimal zero-waste infrastructure | Medium | High | Plan includes mail-order and online alternatives; does not assume local bulk stores exist |
| Dietary restriction edge cases not covered in meal planner | Low | Medium | sub-circular-planner explicitly handles: vegan, vegetarian, gluten-free, nut allergy |
