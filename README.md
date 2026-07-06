# Zero-waste Household Lifestyle Manager

A domain-expert Claude skill that transforms any household into a zero-waste home
through an evidence-based, personalized journey. It audits waste streams, applies
world-class circular-economy frameworks, generates a week-by-week zero-waste action
plan (shopping, root-to-stem meals, DIY alternatives), and continuously refreshes its
knowledge base from authoritative sources via a self-updating crawl pipeline.

> Part of the **lifestyle-personal** skill cluster.

## Why this skill

Generic zero-waste advice fails because it ignores household size, local recycling
infrastructure, budget constraints, dietary habits, and lifestyle realities. This
skill closes that gap with a structured 4-stage pipeline grounded in measurable
Life Cycle Assessment (LCA) evidence — not vague "better for the planet" claims.

## Frameworks applied

- **ZWIA** Zero Waste Hierarchy (90%+ diversion target)
- **Ellen MacArthur Foundation** Circular Economy (Eliminate / Circulate / Regenerate)
- **Bea Johnson 5R** methodology (Refuse > Reduce > Reuse > Recycle > Rot)
- **R-Hierarchy** (Potting et al. 2017) extended 9R/10R ordering
- **LCA** emission factors (IPCC AR6, EPA, Danish EPA) for kg CO2e quantification
- **UN SDG 12** (halve food waste, reduce waste generation by 2030)

## Harness flow

```
/zero-waste-household-manager
  Step 1 -> sub-profile-intake        : Household Profile (size, location, budget, habits, diet)
  Step 2 -> sub-waste-auditor         : 6-category audit, kg + kg CO2e/year, ZWIA diversion %
  Step 3 -> sub-circular-planner      : Weekly shopping + root-to-stem meal + DIY alternatives
  Step 4 -> sub-improvement-roadmap   : Effort/Impact matrix, 90-day SMART roadmap, community resources
  Step 5 -> MAIN SYNTHESIS            : Zero-waste Household Report (all 7 quality gates checked)
```

## Repository layout

```
.
+- CLAUDE.md                              Skill identity + harness flow + cross-skill integration
+- PROJECT-detail.md                      Full technical specification
+- PROJECT-DEVELOPMENT-PHASE-TRACKING.md  Phase-by-phase build roadmap (all phases complete)
+- SECOND-KNOWLEDGE-BRAIN.md             Self-improving domain knowledge base
+- progression.json                       Cluster progression state (skill marked completed)
+- README.md                              This file
+- LICENSE                                MIT
+- skills/
|   +- main.md                            Main harness entry point + 7 quality gates + output format
|   +- sub-profile-intake.md              Household profiling Q&A
|   +- sub-waste-auditor.md               6-category waste audit + footprint computation
|   +- sub-circular-planner.md            Weekly shop / eat / make plan generator
|   +- sub-improvement-roadmap.md         Effort/impact roadmap + community resources
+- schema/
|   +- household-profile.schema.json      Standardized Household Profile (Draft 2020-12), cluster-reusable
+- tools/
|   +- knowledge_updater.py               crawl4ai self-update pipeline (weekly, deduped, scored)
|   +- requirements.txt                   Python dependencies
+- tests/
    +- test-scenarios.md                  9 test scenarios (beginner -> advanced + edge cases)
    +- smoke_test.py                      Offline integration smoke test (4-stage flow + 7 quality gates)
```

## Quick start

### Run the integration smoke test (offline, no network, no model run)

```powershell
python tests/smoke_test.py -v
```

Expected: **49/49 quality-gate checks pass** across 7 representative household fixtures
(beginner suburban, urban apartment, rural gluten-free, budget-constrained, advanced
vegan, vegan Seattle, Jakarta broken-recycling).

### Run the knowledge-base self-update (requires network)

```powershell
pip install -r tools/requirements.txt
python tools/knowledge_updater.py --test       # connectivity check only
python tools/knowledge_updater.py --dry-run   # preview new entries, no writes
python tools/knowledge_updater.py             # full weekly crawl + append
```

Schedule weekly (recommended Monday 06:00 local). See the cron reference block at the
bottom of `tools/knowledge_updater.py`.

## Cross-skill reuse

The **Household Profile** produced by `sub-profile-intake` conforms to the versioned JSON
Schema in `schema/household-profile.schema.json` (`schema_version` `1.0.0`). Peer
lifestyle-personal skills (nutrition-planner, travel-planner, household-budget-planner)
may consume this document read-only to obtain household context without re-collecting it.
Consumers MUST validate against the schema before use.

## Quality gates (verified before the final report)

1. Profile completeness  2. Audit coverage (6 categories)  3. Plan actionability
4. Evidence citations  5. Roadmap SMART check  6. Community resource verification
7. Framework alignment (ZWIA / CE / 5R / R-Hierarchy)

## License

MIT — see [LICENSE](LICENSE).