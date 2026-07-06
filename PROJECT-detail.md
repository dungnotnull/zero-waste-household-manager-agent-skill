# PROJECT-detail.md — Skill #237: Zero-waste Household Lifestyle Manager

## Executive Summary

The Zero-waste Household Lifestyle Manager is a domain-expert Claude skill that guides any household — regardless of starting point — through a structured, evidence-based journey toward a zero-waste lifestyle. It conducts a personalized waste audit, applies globally recognized circular economy frameworks, produces a week-by-week action plan covering food, packaging, textiles, electronics, and personal care, and continuously updates its knowledge from authoritative green living communities and academic research. The skill is designed to be practical (every recommendation is immediately actionable), locally aware (recycling rules vary by municipality), and self-improving (knowledge base grows via a weekly crawl pipeline).

---

## Problem Statement

### Domain Context
Global municipal solid waste generation exceeded 2.01 billion tonnes in 2022, with projections reaching 3.40 billion tonnes by 2050 (World Bank). Food waste alone accounts for roughly 8–10% of global greenhouse gas emissions (IPCC AR6). Single-use plastics represent 36% of all plastic production, with only 9% ever recycled globally (OECD, 2022). Yet, the zero-waste movement demonstrates that 80–90% landfill diversion is achievable at the household level without significant lifestyle sacrifice.

### The Gap
General zero-waste advice fails households because:
1. Local recycling infrastructure varies dramatically by municipality.
2. Household composition (size, dietary restrictions, budget) determines which solutions are feasible.
3. High-effort changes (e.g., making all personal care products from scratch) often have lower impact than low-effort behavioral changes (e.g., composting).
4. There is no structured prioritization: households attempt everything at once and burn out.
5. Single-use plastic alternatives are rapidly evolving — static guides go stale.

### Motivation
A skill that combines household profiling, waste stream auditing, circular economy planning, and a self-updating knowledge base can close all four gaps simultaneously, turning overwhelming advice into a prioritized, achievable weekly plan.

---

## Target Users & Use Cases

### Primary Users
- Households at any zero-waste stage: beginners (>50% landfill waste), intermediate (compost + some bulk buying), advanced (approaching ZWIA 90% diversion target)
- Individuals seeking to reduce their carbon footprint through household behavior change
- Sustainability-conscious parents planning family meal and shopping routines

### Trigger Examples
| User Says | Skill Does |
|-----------|-----------|
| "Help me start a zero-waste household" | Full intake + audit + beginner-level circular plan |
| "Audit my household waste" | sub-waste-auditor only — produces waste footprint score + impact ranking |
| "Plan this week's zero-waste meals" | sub-circular-planner — root-to-stem meal plan using available ingredients |
| "What can I replace instead of plastic wrap?" | Targeted plastic alternatives lookup via WebSearch + knowledge base |
| "How do I recycle X in [city]?" | WebSearch for local municipal rules |
| "Show me my progress toward zero waste" | sub-improvement-roadmap — progress dashboard vs. ZWIA targets |
| "Give me DIY alternatives for bathroom products" | sub-circular-planner — DIY personal care module |

---

## Harness Architecture

```
/zero-waste-household-manager
│
├── STAGE 1: INTAKE
│   └── sub-profile-intake
│       ├── Input: household size, location, budget, dietary restrictions, current habits
│       ├── Output: Household Profile JSON
│       └── Quality Gate: all required fields captured; location validated for local rules lookup
│
├── STAGE 2: WASTE AUDIT
│   └── sub-waste-auditor
│       ├── Input: Household Profile JSON
│       ├── Process: categorize waste streams (food, packaging, textile, e-waste, bathroom, kitchen)
│       ├── Tools: WebSearch (local recycling rules), SECOND-KNOWLEDGE-BRAIN.md
│       ├── Output: Waste Audit Report (category scores, footprint kg CO2e/year, ZWIA diversion %)
│       └── Quality Gate: all 6 waste categories scored; footprint estimate cited to source
│
├── STAGE 3: CIRCULAR PLAN
│   └── sub-circular-planner
│       ├── Input: Waste Audit Report + Household Profile
│       ├── Process: weekly shopping list (bulk/package-free), meal plan (root-to-stem), DIY alternatives
│       ├── Tools: WebSearch, WebFetch (GoZeroWaste, ZeroWasteHome recipes), SECOND-KNOWLEDGE-BRAIN.md
│       ├── Output: Weekly Circular Living Plan (3 sections: shop, eat, make)
│       └── Quality Gate: every recommendation has evidence source; no recommendation requires unavailable local infrastructure
│
├── STAGE 4: IMPROVEMENT ROADMAP
│   └── sub-improvement-roadmap
│       ├── Input: Waste Audit Report + Household Profile + Current Plan
│       ├── Process: effort/impact matrix scoring, ZWIA target-setting, community resource mapping
│       ├── Tools: WebSearch (repair cafés, zero-waste shops, swap events by location)
│       ├── Output: 90-Day Improvement Roadmap + Progress Metrics
│       └── Quality Gate: roadmap actions are SMART; community resources verified reachable
│
└── STAGE 5: SYNTHESIS
    └── Main Harness
        ├── Input: outputs from all 4 stages
        ├── Process: assemble final Zero-waste Household Report
        └── Output: Final deliverable (see Output Format)
```

---

## Full Sub-Skill Catalog

### sub-profile-intake
- **Purpose:** Gather all household-specific data needed to personalize the zero-waste plan
- **Inputs:** User conversation (structured Q&A)
- **Outputs:** Household Profile JSON with fields: household_size, location (city/country), budget_tier (low/medium/high), dietary_restrictions, current_habits (compost: Y/N, bulk_buying: Y/N, etc.), top_pain_points
- **Tools:** User conversation; WebSearch (local municipality recycling guide URL)
- **Quality Gate:** All 7 profile fields populated; local recycling URL confirmed active

### sub-waste-auditor
- **Purpose:** Audit current household waste across 6 categories and compute a waste footprint
- **Inputs:** Household Profile JSON
- **Outputs:** Waste Audit Report — category scores (0–100), estimated annual waste kg and kg CO2e, ZWIA diversion % estimate, top 3 impact areas
- **Tools:** SECOND-KNOWLEDGE-BRAIN.md (MSW composition benchmarks), WebSearch (local facility lookup)
- **Quality Gate:** All 6 categories scored (food, packaging, textile, e-waste, bathroom, kitchen); CO2e estimate cited; ZWIA diversion % calculated

### sub-circular-planner
- **Purpose:** Create a practical weekly zero-waste living plan covering shopping, eating, and DIY making
- **Inputs:** Waste Audit Report + Household Profile
- **Outputs:** Weekly Circular Living Plan with 3 sections: (1) Shopping List (bulk/package-free), (2) Zero-waste Meal Plan (root-to-stem, FIFO), (3) DIY Alternatives List (bathroom, kitchen, cleaning)
- **Tools:** WebSearch (local bulk stores, zero-waste shops), WebFetch (GoZeroWaste recipes, ZeroWasteHome DIY guides), SECOND-KNOWLEDGE-BRAIN.md
- **Quality Gate:** Shopping list uses locally available sources; meal plan eliminates ingredient waste; at least 3 DIY alternatives per category with sourced instructions

### sub-improvement-roadmap
- **Purpose:** Prioritize zero-waste improvements by effort/impact and establish progress metrics toward ZWIA 90% diversion target
- **Inputs:** Waste Audit Report + Household Profile + Weekly Plan
- **Outputs:** 90-Day Improvement Roadmap (effort/impact matrix table, SMART actions, milestone check-ins), Community Resource Map (repair cafés, zero-waste shops, swap events, composting sites), Progress Metrics Dashboard template
- **Tools:** WebSearch (community resources by location), SECOND-KNOWLEDGE-BRAIN.md
- **Quality Gate:** All roadmap actions are SMART; effort/impact matrix cited to LCA evidence; community resources have verified URLs and operating status

---

## Skill File Format Specification

### Frontmatter Schema (all skill files)
```yaml
---
name: zero-waste-household-manager   # or sub-skill name
description: One-line summary for /help and skill picker
---
```

### Required Sections in main.md
1. `## Role & Persona` — who Claude becomes
2. `## Workflow` — numbered steps with sub-skill invocations
3. `## Sub-skills Available` — table of child skills
4. `## Tools` — tool list with purpose
5. `## Output Format` — exact structure of final report
6. `## Quality Gates` — pre-output checklist

---

## E2E Execution Flow

```
1. User invokes /zero-waste-household-manager
2. Main harness greets user, explains the 4-stage process, sets expectations
3. INVOKE sub-profile-intake → collect household data (5–10 turns of structured Q&A)
4. VALIDATE profile completeness → if fields missing, re-prompt
5. INVOKE sub-waste-auditor → present Waste Audit Summary to user for confirmation
6. User confirms or corrects audit assumptions
7. INVOKE sub-circular-planner → present Weekly Circular Living Plan draft
8. User may request adjustments (dietary preferences, budget changes)
9. INVOKE sub-improvement-roadmap → present 90-Day Roadmap + Community Resources
10. SYNTHESIZE: assemble final Zero-waste Household Report (all 4 outputs integrated)
11. QUALITY GATE CHECK: run all 4 sub-skill quality gates before presenting final report
12. Present final report; offer to schedule knowledge_updater.py for weekly self-update
```

### Branching Logic
- If user only wants a quick audit (no full plan): skip Steps 7–9, go directly to Step 10 partial report
- If local recycling data unavailable: clearly flag limitation; use national/regional defaults
- If budget is "low": filter DIY alternatives to free/near-free options only
- If household has dietary restrictions: sub-circular-planner uses restricted ingredient database

### Error Handling
- WebSearch/WebFetch unavailable → fall back to SECOND-KNOWLEDGE-BRAIN.md; signal limitation
- Location not found → ask user to specify nearest major city
- Conflicting local recycling rules → present both; recommend user verify with municipality

---

## SECOND-KNOWLEDGE-BRAIN Integration

### Sources
| Source | Type | Crawl Method | Frequency |
|--------|------|-------------|-----------|
| zwia.org | Standards/news | WebFetch + crawl4ai | Weekly |
| gozerowaste.com | Blog/guides | crawl4ai | Weekly |
| ellenmacarthurfoundation.org | Publications | WebFetch | Weekly |
| treehugger.com | News/tips | crawl4ai | Weekly |
| earth911.com | Recycling data | crawl4ai | Weekly |
| Journal of Cleaner Production | Research | crawl4ai (RSS/DOI) | Weekly |
| zerowastehome.com | DIY guides | WebFetch | Monthly |
| litterless.com | Bulk store directory | WebFetch | Monthly |

### Crawl Config
- **Search queries:** "zero waste household 2026", "plastic alternatives", "circular economy home", "food waste reduction", "zero waste recycling rates"
- **Relevance keywords:** zero-waste, circular economy, plastic-free, food waste, composting, upcycling, package-free, R-hierarchy
- **Append format:** see SECOND-KNOWLEDGE-BRAIN.md Self-Update Protocol

---

## Supporting Tools Spec

### tools/knowledge_updater.py
- **Inputs:** SECOND-KNOWLEDGE-BRAIN.md (existing entries for dedup), config (sources, keywords)
- **Outputs:** Updated SECOND-KNOWLEDGE-BRAIN.md with new entries appended; dedup log
- **Schedule:** Weekly cron (recommended: Monday 06:00 local time)
- **Dedup method:** URL/DOI hash check against existing entries
- **Scoring:** Recency score (days since publication, exponential decay) × Relevance score (keyword match count / total keywords)

---

## Quality Gates Definition

The main harness MUST verify all of the following before presenting the final report:

1. **Profile completeness:** All 7 household profile fields populated and consistent
2. **Audit coverage:** All 6 waste categories scored with cited benchmarks
3. **Plan actionability:** Every shopping, meal, and DIY recommendation available in user's location
4. **Evidence citations:** All quantitative claims (CO2e, diversion %) cite a named source
5. **Roadmap SMART check:** Every 90-day action is Specific, Measurable, Achievable, Relevant, Time-bound
6. **Community resource verification:** At least 3 local resources confirmed with active URLs or contact info
7. **Framework alignment:** Audit scores mapped to ZWIA, Ellen MacArthur CE, and Bea Johnson 5R frameworks

---

## Test Scenarios

See `tests/test-scenarios.md` for full scenario text. Summary:

| # | Scenario | Expected Outcome |
|---|----------|-----------------|
| 1 | Beginner family of 4, suburban US | Full audit + meal plan + 90-day roadmap; composting + bulk buying as top priorities |
| 2 | Urban solo professional, small apartment | Space-constrained plan; bokashi over worm bin; focus on packaging and food waste |
| 3 | Large family, rural area, no bulk stores | Plan adapted to online/mail-order zero-waste alternatives; local composting site search |
| 4 | Budget-constrained household (low tier) | Free/near-free DIY only; library swap events; no premium product recommendations |
| 5 | Advanced user near ZWIA 90% target | Gap analysis only; advanced techniques (textile swap, e-waste repair café) |
| 6 | User with dietary restriction (vegan) | Vegan root-to-stem meal plan; no animal product waste estimates |
| 7 | User in city with limited recycling | Clearly flagged limitations; alternative disposal methods recommended |

---

## Key Design Decisions

1. **Waste audit before recommendations:** Skipping the audit leads to generic advice; the audit grounds every recommendation in the household's specific waste profile.
2. **R-Hierarchy ordering:** Refuse and Reduce actions always appear before Recycle and Rot — this prevents the common mistake of optimizing recycling when elimination is possible.
3. **Local-first sourcing:** The skill searches for local solutions before recommending online alternatives; this reduces shipping emissions and supports local zero-waste businesses.
4. **Effort/impact matrix over alphabetical listing:** Prioritizing by impact ensures households tackle high-value changes first, preventing burnout from low-value efforts.
5. **LCA evidence over anecdote:** All environmental claims are grounded in Life Cycle Assessment studies, not community blog posts, ensuring recommendations are defensible.
6. **Weekly cadence for plans:** A weekly plan is concrete enough to execute but flexible enough to accommodate schedule changes.
7. **Self-improving knowledge base:** Because plastic alternatives and zero-waste products evolve rapidly, a static knowledge base would go stale within months; the crawl pipeline ensures the skill stays current.
8. **Graceful degradation:** If live web tools are unavailable, the skill serves the most current SECOND-KNOWLEDGE-BRAIN.md snapshot and clearly flags the limitation rather than silently using stale data.
