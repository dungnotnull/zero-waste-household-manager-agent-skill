---
name: zero-waste-improvement-roadmap
description: Prioritize zero-waste improvements using an evidence-based Effort/Impact Matrix, build a 90-day SMART action roadmap toward ZWIA 90% diversion targets, and map local community resources (repair cafés, bulk stores, swap events, composting sites).
---

## Purpose

The most common reason zero-waste journeys stall is attempting too many changes at once, or starting with low-impact changes (switching to bamboo toothbrush) while ignoring high-impact ones (eliminating food waste). This sub-skill solves that by scoring every potential household change on an evidence-based Effort/Impact Matrix (using LCA emission factors), building a 90-day phased roadmap with SMART actions, and grounding targets in the ZWIA 90% diversion standard. It also maps the community ecosystem (repair cafés, swap events, bulk stores, composting programs) that accelerates progress at low or zero cost.

---

## Inputs

- Waste Audit Report (scores, CO2e per category, top impact areas)
- Household Profile JSON (location, budget tier, current habits)
- Weekly Circular Living Plan (already-committed actions to exclude from roadmap)
- SECOND-KNOWLEDGE-BRAIN.md (effort/impact benchmarks, community resource patterns)
- WebSearch (repair cafés, zero-waste shops, swap events, composting drop-off by city)

---

## Workflow

### Step 1: Build the Change Inventory
Compile the full list of potential zero-waste improvements for this household. Source from:
- Waste Audit top 3 impact areas → primary candidates
- Remaining low-scoring categories → secondary candidates
- Standard zero-waste progression (ZWIA hierarchy) → baseline inventory

**Standard Change Inventory (all households):**
| Change | Category | LCA Impact (kg CO2e/yr saved) | Source |
|--------|----------|------------------------------|--------|
| Start composting food scraps | Food | 100–400 kg CO2e/yr (eliminates landfill methane) | EPA, IPCC AR6 |
| Weekly meal planning (eliminate food waste) | Food | 150–600 kg CO2e/yr | WRAP 2021 |
| Switch to reusable produce bags | Packaging | 5–20 kg CO2e/yr | Danish EPA LCA 2018 |
| Buy dry goods in bulk | Packaging | 30–120 kg CO2e/yr | Ellen MacArthur CE |
| Switch to shampoo/conditioner bars | Bathroom | 8–25 kg CO2e/yr | Plastic Pollution Coalition |
| Replace plastic wrap with beeswax wraps | Kitchen | 4–15 kg CO2e/yr | GoZeroWaste |
| Switch to safety razor | Bathroom | 3–10 kg CO2e/yr | ZWIA |
| Replace paper towels with cloth rags | Kitchen | 10–40 kg CO2e/yr | EPA |
| Buy second-hand clothing | Textiles | 40–150 kg CO2e/yr | Niinimäki et al. 2020 |
| Repair clothing instead of replacing | Textiles | 20–80 kg CO2e/yr | Cooper 2013 |
| Donate/resell electronics instead of trashing | E-waste | 15–70 kg CO2e/yr | (e-waste LCA) |
| Use certified e-waste recycler | E-waste | 10–30 kg CO2e/yr | e-Stewards |
| Switch to reusable water bottle | Packaging | 20–60 kg CO2e/yr | EPA |
| Replace cleaning products with DIY/bulk | Kitchen | 15–50 kg CO2e/yr | GoZeroWaste |
| Join/create a food-sharing/buy-nothing group | Misc | 10–50 kg CO2e/yr | community-based |

**Household-specific additions:** Based on Waste Audit categories scoring below 3, add targeted changes.

---

### Step 2: Score Each Change on Effort/Impact Matrix
For each change in the inventory:

**Impact Score (1–5):**
| Score | Annual CO2e Saved |
|-------|------------------|
| 5 | > 200 kg CO2e/yr |
| 4 | 100–200 kg CO2e/yr |
| 3 | 30–100 kg CO2e/yr |
| 2 | 10–30 kg CO2e/yr |
| 1 | < 10 kg CO2e/yr |

**Effort Score (1–5, lower = harder):**
| Score | Effort Level |
|-------|-------------|
| 5 | Zero effort: one-time purchase or sign-up; costs nothing |
| 4 | Low effort: minor habit change; <$20 investment; available locally |
| 3 | Medium effort: behavioral change required; $20–50 investment OR needs local sourcing |
| 2 | High effort: significant habit change; $50+ investment; requires DIY or sourcing |
| 1 | Very high effort: requires new skills, significant time, or unavailable locally |

**Priority Score = Impact × Effort (higher = act sooner)**
- Maximum: 5 × 5 = 25 (high impact, zero effort)
- Minimum: 1 × 1 = 1 (low impact, very high effort)

**Budget filter:** Remove any changes with Effort Score downgraded by cost if budget tier = "low" and cost > $10.

---

### Step 3: Rank and Select Top 10 Priority Changes
Sort by Priority Score descending. Select top 10 (or all if < 10 applicable to this household).

Exclude changes already committed to in the Weekly Circular Living Plan (mark as "In Progress").

**Example output table:**
```
EFFORT/IMPACT PRIORITY MATRIX
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
| Rank | Change | Impact (CO2e/yr) | Effort | Priority | Framework | Status |
|------|--------|-----------------|--------|----------|-----------|--------|
| 1 | Start composting | 250 kg | 4 | 20 | ZWIA: Rot | New |
| 2 | Weekly meal planning | 300 kg | 4 | 20 | 5R: Reduce | New |
| 3 | Buy dry goods in bulk | 80 kg | 4 | 16 | CE: Circulate | In Progress |
| 4 | Switch to shampoo bars | 15 kg | 5 | 15 | 5R: Reuse | New |
| 5 | Cloth rags → paper towels | 25 kg | 5 | 15 | 5R: Refuse | New |
| ... | ...     | ...     | ...  | ...      | ...       | ...  |
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

### Step 4: Build the 90-Day SMART Roadmap

Organize top-priority changes into 3 monthly phases:

**Phase 1 — Month 1: Quick Wins (Days 1–30)**
Goal: Capture the highest Priority Score changes that require minimal new infrastructure.
Criteria: Effort Score ≥ 4; changes that work with existing behavior patterns.

For each action:
```
Action: [Specific change]
SMART Target: [Measurable goal by Day 30]
Effort required: [One-time setup / Daily habit / Weekly habit]
Expected CO2e saving: [X kg CO2e by Day 30]
Framework basis: [ZWIA level / 5R step / CE principle]
Resources needed: [Store link / DIY guide / Community group]
Check-in milestone: Day 30 — [What to measure]
```

**Phase 2 — Month 2: Habit Formation (Days 31–60)**
Goal: Consolidate Month 1 habits; introduce medium-effort changes.
Criteria: Effort Score 3–4; changes requiring new routines or small equipment.

**Phase 3 — Month 3: Systems (Days 61–90)**
Goal: Install durable systems that require no ongoing effort once set up (composting, bulk shopping route, DIY batch production).
Criteria: Any Priority Score > 10 not yet covered.

---

### Step 5: Map Community Resources
WebSearch for local zero-waste community resources. Search queries:
- "repair café [city]" → repaircafe.org directory check
- "zero waste swap event [city]"
- "buy nothing group [city]"
- "food composting drop-off [city]"
- "clothing swap [city]"
- "tool library lending [city]"

For each found resource, capture:
- Name
- Type (repair café / swap event / composting / tool library / bulk store / zero-waste shop)
- Address or URL
- Operating schedule (days/times)
- What is accepted/offered
- Cost (free / membership / per-session fee)

Present as Community Resource Map:
```
COMMUNITY RESOURCES — [City]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
| Resource | Type | Location | Schedule | Cost | URL |
|----------|------|----------|----------|------|-----|
| [Name] | Repair café | [Address] | [Days] | Free | [URL] |
| [Name] | Bulk store | [Address] | [Hours] | Pay per item | [URL] |
| [Name] | Swap event | [Address] | Monthly | Free | [URL] |
...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

If fewer than 3 local resources found: supplement with verified online communities (Zero Waste Home Facebook Group, r/ZeroWaste, Buy Nothing Project Facebook Groups).

---

### Step 6: Set ZWIA-Aligned Progress Targets

Calculate the household's current diversion % from the Waste Audit. Set forward-looking milestones:

```
PROGRESS TARGETS — ZWIA 90% Diversion Goal
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Current diversion %: [X]%
Month 1 target: [X + 10]% (composting + meal planning implemented)
Month 3 target: [X + 20]% (full Phase 1–3 roadmap complete)
Month 6 target: [X + 30]%
Month 12 target: 90% (ZWIA certified zero-waste household level)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Progress Metrics Dashboard (track weekly):**
| Metric | Baseline | Month 1 | Month 3 | Month 12 |
|--------|----------|---------|---------|----------|
| ZWIA Diversion % | [X]% | [X+10]% | [X+20]% | 90% |
| Food waste (kg/week) | [X] | [X×0.7] | [X×0.4] | [X×0.1] |
| Plastic items bought/week | [X] | [X×0.7] | [X×0.4] | [X×0.1] |
| Compost output (kg/month) | 0 | [X] | [X×1.5] | [X×2] |
| New clothing items bought (year) | [X] | — | [X×0.5] | [X×0.3] |

---

### Step 7: Present and Confirm Roadmap

Present the 90-Day Roadmap + Community Resource Map to the user. Ask:
- "Are any Month 1 actions not feasible for you? I can swap them out for alternatives."
- "Did I miss any local resources you're already aware of?"

Apply adjustments and finalize.

---

## Outputs

### 90-Day Improvement Roadmap
- Effort/Impact Priority Matrix (top 10 changes, ranked)
- Month 1 SMART actions (Quick Wins)
- Month 2 SMART actions (Habit Formation)
- Month 3 SMART actions (Systems)
- Community Resource Map (local + online)
- Progress Metrics Dashboard template
- ZWIA-aligned 12-month diversion % targets

---

## Quality Gate

Before passing 90-Day Roadmap to main harness synthesis:

- [ ] Effort/Impact Matrix covers at least 10 potential changes (or all applicable if household already implements many)
- [ ] All Priority Scores calculated using Impact × Effort formula with cited LCA sources
- [ ] Each roadmap action is SMART: Specific (what exactly), Measurable (metric + target), Achievable (within budget/effort tier), Relevant (maps to a top impact area), Time-bound (specific day/week/month target)
- [ ] At least 3 community resources confirmed with verifiable URLs or contact info
- [ ] Progress Metrics Dashboard targets are calibrated to ZWIA 90% diversion standard
- [ ] Month 1 actions are genuinely achievable within 30 days given household profile (not aspirational)
- [ ] Framework alignment: each action labeled with ZWIA level, 5R step, or CE principle
