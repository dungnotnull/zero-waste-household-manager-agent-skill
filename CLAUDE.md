# CLAUDE.md — Skill: Zero-waste Household Lifestyle Manager

## Skill Identity
- **Skill Name:** zero-waste-household-manager
- **Tagline:** Transform your household into a zero-waste home with evidence-based circular living guidance
- **Cluster:** lifestyle-personal
- **Current Phase:** Phases 0–5 complete; production-ready (M0–M5 achieved)

---

## Problem This Skill Solves

Most households generate far more waste than necessary — not from laziness but from a lack of structured, actionable guidance tailored to their specific situation. Generic zero-waste advice ("buy less plastic") fails because it ignores household size, local recycling infrastructure, budget constraints, dietary habits, and lifestyle realities. This skill solves that gap by conducting a rigorous household waste audit, applying world-class frameworks (ZWIA, Ellen MacArthur Circular Economy, Bea Johnson's 5R methodology), and generating a fully personalized weekly zero-waste action plan — complete with meal menus that eliminate food waste, DIY alternatives to single-use products, and a prioritized improvement roadmap grounded in Life Cycle Assessment evidence.

---

## Harness Flow Summary

```
/zero-waste-household-manager
  Step 1 → sub-profile-intake        : Gather household profile, habits, local rules, budget
  Step 2 → sub-waste-auditor         : Audit current waste streams, estimate footprint, rank impact areas
  Step 3 → sub-circular-planner      : Build weekly zero-waste plan (shopping, meal, DIY alternatives)
  Step 4 → sub-improvement-roadmap   : Prioritize changes by effort/impact; track toward ZWIA targets
  Step 5 → MAIN SYNTHESIS            : Assemble final Zero-waste Household Report
```

---

## Sub-Skills List

| File | Description |
|------|-------------|
| `skills/sub-profile-intake.md` | Collects household size, location, waste habits, local recycling rules, budget, and lifestyle constraints |
| `skills/sub-waste-auditor.md` | Audits waste streams by category (food, packaging, textile, e-waste, bathroom, kitchen), computes waste footprint score, identifies top impact areas |
| `skills/sub-circular-planner.md` | Creates weekly circular living plan: zero-waste shopping list, root-to-stem meal plan, DIY product alternatives |
| `skills/sub-improvement-roadmap.md` | Prioritizes improvements by effort/impact matrix, sets ZWIA-aligned targets, recommends community resources and progress metrics |

---

## Tools Required

- **WebSearch** — search for local recycling rules, zero-waste shops, repair cafés by location
- **WebFetch** — fetch ZWIA standards, Ellen MacArthur CE publications, GoZeroWaste resources
- **Read** — read SECOND-KNOWLEDGE-BRAIN.md for cached knowledge when live search unavailable
- **Write** — produce the final Zero-waste Household Report and update knowledge base
- **Bash** — run knowledge_updater.py for self-updating knowledge pipeline

---

## Knowledge Sources (for Crawl Pipeline)

- Zero Waste International Alliance: https://zwia.org/
- GoZeroWaste: https://www.gozerowaste.com/
- Ellen MacArthur Foundation: https://ellenmacarthurfoundation.org/
- Treehugger: https://www.treehugger.com/
- Earth911: https://earth911.com/
- Journal of Cleaner Production (Elsevier): https://www.sciencedirect.com/journal/journal-of-cleaner-production
- Zero Waste Home (Bea Johnson): https://www.zerowastehome.com/
- Litterless: https://www.litterless.com/
- Plastic Pollution Coalition: https://www.plasticpollutioncoalition.org/

---

## Supporting Python Tools

| File | Description |
|------|-------------|
| `tools/knowledge_updater.py` | crawl4ai pipeline — fetches ZWIA news, GoZeroWaste, Ellen MacArthur Foundation, Treehugger, Earth911, and Journal of Cleaner Production; appends new entries to SECOND-KNOWLEDGE-BRAIN.md weekly |

---

## Active Development Tasks

- [x] Phase 0: Architecture document complete (this file)
- [x] Phase 1: Core sub-skills — sub-profile-intake, sub-waste-auditor, sub-circular-planner
- [x] Phase 2: Main harness (skills/main.md) + Quality Gates
- [x] Phase 3: SECOND-KNOWLEDGE-BRAIN.md initial population
- [x] Phase 3b: knowledge_updater.py crawl4ai pipeline
- [x] Phase 4: Testing (tests/test-scenarios.md, 8 scenarios)
- [x] Phase 5: sub-improvement-roadmap + cross-skill integration + Household Profile schema + smoke test

---

## References to Other Root Docs

- `PROJECT-detail.md` — Full technical specification for this skill
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — Phase-by-phase build roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — Self-improving domain knowledge base (zero-waste, circular economy)


## Cross-Skill Integration (Phase 5)

This skill is part of the **lifestyle-personal** cluster and follows the cluster-wide reuse contract so its outputs can feed peer skills without renegotiation.

### Reusable Household Profile Schema
- Schema: `schema/household-profile.schema.json` (JSON Schema Draft 2020-12, `schema_version` `1.0.0`).
- Produced by `sub-profile-intake` and consumed verbatim by every downstream sub-skill in this skill.
- Peer lifestyle-personal skills (e.g., nutrition-planner, travel-planner, household-budget-planner) MAY consume the same document to obtain household size, location, budget tier, and dietary restrictions without re-collecting them.
- Versioning contract: breaking changes bump `schema_version`; consumers MUST validate against the schema before use. A reference validator and offline smoke test live in `tests/smoke_test.py`.

### Cross-Cluster Knowledge Sharing
- **Health & Wellness cluster** -> nutrition / meal-planning knowledge (root-to-stem cooking, dietary-restriction ingredient databases) can be imported as a read-only knowledge module to enrich `sub-circular-planner`.
- **Travel & Mobility cluster** -> travel-planner can reuse `location.local_rules` and the R-Hierarchy (Refuse/Reduce) to generate low-waste trip kits and zero-waste travel packing lists.
- **Finance cluster** -> budget-planner can reuse `budget_tier` and the cost-savings framing in `sub-improvement-roadmap` (FIFO meal planning, cloth rags) to quantify household savings.
- All sharing is one-way (read-only) from this skill's standardized outputs; no peer skill mutates the Household Profile.

### Complementary Skill References
- `nutrition-planner` (health-wellness) - ingredient overlap and dietary restriction handling
- `travel-planner` (travel-mobility) - zero-waste travel kits derived from this skill's shopping list pattern
- `household-budget-planner` (finance) - quantified cost savings from zero-waste changes

### Integration Smoke Test
- `tests/smoke_test.py` runs a deterministic, offline 4-stage simulation (intake -> audit -> plan -> roadmap) over 7 representative fixtures and verifies all 7 quality gates. Run: `python tests/smoke_test.py -v`.
- Result: 49/49 gate checks pass across beginner, urban-apartment, rural-gluten-free, budget-constrained, advanced-vegan, vegan-Seattle, and Jakarta broken-recycling fixtures.