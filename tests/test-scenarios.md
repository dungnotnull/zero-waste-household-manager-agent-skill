# test-scenarios.md — Skill #237: Zero-waste Household Lifestyle Manager

## Test Overview

| # | Scenario | User Type | Key Test Focus | Sub-skills Exercised |
|---|----------|-----------|---------------|---------------------|
| 1 | Beginner family, suburban US | Beginner (4 people) | Full pipeline; top priorities = compost + meal planning | All 4 |
| 2 | Urban solo professional, small apartment | Beginner (1 person) | Space constraints; bokashi vs. worm bin; packaging focus | All 4 |
| 3 | Large rural family, no bulk stores | Intermediate (6 people) | Rural adaptation; online alternatives; local composting sites | All 4 |
| 4 | Budget-constrained household | Beginner (3 people) | Low-budget filter; free/DIY only; no premium products | All 4 |
| 5 | Advanced user near ZWIA 90% target | Advanced (2 people) | Gap analysis; advanced techniques; community leadership | Auditor + Roadmap |
| 6 | Vegan household with dietary restrictions | Intermediate (2 people) | Vegan meal plan; plant-based waste audit; textile focus | All 4 |
| 7 | City with limited/broken recycling | Beginner (3 people) | Graceful degradation; recycling unavailable; source reduction emphasis | All 4 |
| 8 | Offline mode (WebSearch unavailable) | Any | Graceful degradation; knowledge brain fallback; limitation flagging | All 4 (degraded) |

---

## Scenario 1: Beginner Family of 4, Suburban US

### Setup
- Household: 2 adults, 2 children (ages 8, 11), 1 dog
- Location: Austin, Texas, USA (suburban)
- Budget tier: Medium
- Current habits: Separate recycling (blue bin), occasional reusable bags
- Pain points: "Fresh produce always goes bad before we use it", "don't know what's recyclable"
- Dietary restrictions: None

### User Input
"Help me start a zero-waste household. We throw away way too much food and I have no idea what to do with all the plastic packaging."

### Expected Sub-skill Invocations
1. sub-profile-intake → Captures all 6 fields; retrieves Austin recycling guide (austintexas.gov)
2. sub-waste-auditor → Food score: 2/5 (produce waste, no composting); Packaging: 2/5; all 6 categories scored
3. sub-circular-planner → Shopping list (Austin Central Market bulk section, local farmers market); FIFO 7-day meal plan; beeswax wraps + cloth rag DIY
4. sub-improvement-roadmap → Composting + meal planning as top 2 priorities (combined ~500 kg CO2e/yr); Austin Compost It! program found; Repair Café Austin found

### Expected Output Contents
- Waste Audit: Total ≈ 680 kg/year; ZWIA diversion ≈ 35%; Food + Packaging = top impact areas; CO2e ≈ 1,200 kg/year
- Weekly Circular Living Plan: 7-day meal plan using FIFO (pantry audit first); bulk shopping list for Austin; 3 DIY alternatives (beeswax wraps, cloth rags, all-purpose cleaner)
- Roadmap: Month 1 = start composting (Austin Compost It! program, free); meal plan every Sunday; reusable produce bags (Priority Score = 20, 20, 15)
- Community resources: Austin Compost It!, Austin Repair Café, Barton Springs Farmers Market

### Quality Gate Checks
- [ ] Gate 1: All 7 profile fields present (adults=2, children=2, pets=dog, location=Austin TX, budget=medium, habits=recycling+reusable bags, pain points, dietary=none)
- [ ] Gate 2: All 6 waste categories scored (food=2, packaging=2, textiles=3, e-waste=3, bathroom=2, kitchen=2)
- [ ] Gate 3: Shopping list references Austin-specific stores (not generic)
- [ ] Gate 4: CO2e estimates cite EPA 2022 and IPCC AR6
- [ ] Gate 5: "Start composting via Austin Compost It! program" is SMART (specific program, measurable = 0 kg food to landfill/week by Day 30, achievable = free city program, relevant = top CO2e impact, time-bound = Day 30)
- [ ] Gate 6: At least 3 Austin-area resources with URLs
- [ ] Gate 7: Roadmap items labeled with ZWIA hierarchy level (Rot = composting)

### Pass Criteria
All 7 quality gates pass. Output is a complete, professional Zero-waste Household Report, not a chat reply. All recommendations are Austin-specific.

---

## Scenario 2: Urban Solo Professional, Small Apartment

### Setup
- Household: 1 adult
- Location: New York City (Manhattan), USA (urban, dense)
- Budget tier: Medium
- Current habits: None (starting from zero)
- Pain points: "No outdoor space for composting", "tiny kitchen, no storage for bulk items"
- Dietary restrictions: None

### User Input
"I live alone in a tiny Manhattan apartment. I want to reduce waste but I don't have room for a worm bin and there are no bulk stores near me. What can I realistically do?"

### Expected Sub-skill Invocations
1. sub-profile-intake → Note space constraints; NYC has municipal composting program (DSNY)
2. sub-waste-auditor → Packaging score low (1/5 — delivery packaging dominates); food waste moderate (2/5)
3. sub-circular-planner → Focus on packaging reduction; NYC bulk stores (Precycle, Zero Waste Grocery); bokashi system for countertop composting; batch-cook for 1 person (halved recipes); DIY solid toiletries
4. sub-improvement-roadmap → NYC DSNY Food Scrap Drop-off as bokashi alternative; Amazon box recycling consolidation; packaging as #1 priority

### Special Handling
- Worm bin is flagged as space-impractical → recommend bokashi instead (countertop-sized)
- "No bulk stores near me" → WebSearch finds Precycle (NYC) and DSNY food scrap drop-off sites; flag that online mail-order bulk is a valid alternative
- Meal plan sized for 1 person (not 4)

### Expected Output Contents
- Bokashi system recommended over worm bin (no outdoor space, accepts all food including meat/dairy)
- NYC DSNY Food Scrap Drop-off site map linked
- Packaging audit dominates (New Yorkers average 23% more packaging waste from delivery)
- DIY shampoo bars + refillable containers at Precycle
- Roadmap: Packaging (Priority 1), food scrap drop-off enrollment (Priority 2), delivery consolidation (Priority 3)

### Quality Gate Checks
- [ ] Gate 3: All recommendations feasible in a Manhattan apartment (no worm bin, no outdoor space, no car)
- [ ] Gate 5: "Enroll in DSNY Food Scrap Drop-off program" is SMART and time-bound (Day 14: register at dsny.nyc.gov)
- [ ] Gate 6: NYC-specific resources (Precycle store, DSNY program, GrowNYC farmers markets)

### Pass Criteria
No worm bin recommendation. Bokashi correctly identified as the apartment-appropriate composting method. All shopping recommendations are walkable/deliverable to Manhattan.

---

## Scenario 3: Large Rural Family, No Bulk Stores

### Setup
- Household: 2 adults, 4 children, 2 dogs
- Location: Bozeman, Montana, USA (rural, 45-min drive to nearest city)
- Budget tier: Medium
- Current habits: Some food garden; no composting; separate recycling
- Pain points: "No bulk store within 45 minutes", "produce goes bad quickly in big-family quantities"
- Dietary restrictions: Gluten-free (1 child has celiac)

### User Input
"We're a family of 6 in rural Montana. There are no zero-waste shops anywhere near us. We grow some of our own food. Can zero-waste even work for us?"

### Expected Sub-skill Invocations
1. sub-profile-intake → Rural flag; garden noted as existing positive habit; gluten-free dietary restriction captured
2. sub-waste-auditor → Large household scale (multiply all estimates by 6); food score higher due to garden (2.5/5); packaging still low (2/5)
3. sub-circular-planner → Online bulk ordering (Azure Standard, Thrive Market, Package Free Shop); gluten-free root-to-stem meal plan; large-batch cooking (doubled/tripled portions); garden surplus preservation (canning, fermentation)
4. sub-improvement-roadmap → Outdoor composting bin as #1 (property available; large household = high food waste volume); Azure Standard group order as bulk alternative; garden expansion

### Special Handling
- No local bulk stores → WebSearch for "online bulk grocery delivery Montana" and "Azure Standard drop point Montana"
- Garden integration: skill acknowledges and incorporates existing garden produce in meal plan
- Gluten-free filter applied throughout meal plan (rice, quinoa, oats-GF, potatoes, legumes)
- Large household: all estimates scaled ×6

### Expected Output Contents
- Azure Standard delivery option (bulk foods, package-free) as primary bulk alternative
- 7-day gluten-free, root-to-stem meal plan scaled for 6 people
- Garden surplus: canning guide for seasonal preservation (zero-waste preservation)
- Outdoor 3-bin composting system (space available; highest ROI at this household scale)
- Online textile swap/buy-nothing groups for rural area (Facebook Buy Nothing Project)

### Quality Gate Checks
- [ ] Gate 1: Gluten-free restriction captured for 1 child
- [ ] Gate 3: All recommendations acknowledge rural location (no bulk store within 45 min); online alternatives provided for all bulk items
- [ ] Meal plan contains zero gluten-containing ingredients
- [ ] Gate 6: At least 3 resources reachable from Bozeman (Azure Standard drop point, Facebook Buy Nothing Bozeman, MT DEQ recycling guide)

### Pass Criteria
No recommendation requires visiting a store within Bozeman. Gluten-free filter applied to 100% of meal plan. Garden integration acknowledged and incorporated.

---

## Scenario 4: Budget-Constrained Household

### Setup
- Household: 1 adult, 2 children (ages 5, 9)
- Location: Cleveland, Ohio, USA (urban)
- Budget tier: Low (explicitly stated: "I cannot spend any money on this right now")
- Current habits: None
- Pain points: "Zero-waste products are so expensive", "I'm on a tight budget"
- Dietary restrictions: None

### User Input
"I want to be zero-waste but everything I see recommended costs a lot of money. I have almost no budget. Is there a free or nearly-free way to do this?"

### Expected Sub-skill Invocations
1. sub-profile-intake → Budget = Low; explicitly flag that all recommendations must be free or under $5 total
2. sub-waste-auditor → Standard audit; note that low budget affects remediation options
3. sub-circular-planner → Free DIY only: cloth rags from old t-shirts (free — use existing clothes), all-purpose cleaner (vinegar + water, ~$0.50/batch), meal plan using no-purchase ingredients where possible; FIFO reduces food waste at zero cost; Free bulk alternatives: library seed/tool exchange
4. sub-improvement-roadmap → Free-only changes: FIFO meal planning (#1, $0 cost, saves $30–60/month in food costs), cloth rags (#2, $0 — upcycle old t-shirts), composting (#3, DIY 3-bin from pallets = $0 if pallets sourced free from hardware stores)

### Special Handling
- Budget filter = "low": ALL recommendations exclude any product costing > $5
- No premium product recommendations (no "invest in a stainless steel water bottle" unless qualified as "find one at a thrift store for $2")
- Actively highlight cost SAVINGS from zero-waste changes (FIFO saves $30–60/month in food; cloth rags eliminate $3–5/month paper towel spend)
- Cleveland-specific free resources: Cuyahoga County Solid Waste District (free compost bins), Cleveland Public Library Tool Library, Buy Nothing Cleveland Facebook groups

### Expected Output Contents
- All DIY recipes use ingredients costing < $1/batch (vinegar, baking soda, castile soap bar)
- Composting: Free compost bin from Cuyahoga County Solid Waste District (confirmed free program)
- Meal plan: Uses FIFO to eliminate food waste without buying anything new
- Cloth rags: Cut up worn-out clothing (zero cost)
- Financial framing: "These changes will save your household ~$600/year in food and cleaning product costs"

### Quality Gate Checks
- [ ] Gate 3: Every single recommendation is free or under $5 total cost
- [ ] Gate 5: "Request free compost bin from Cuyahoga County Solid Waste District" — SMART and free
- [ ] Gate 6: At least 3 free Cleveland resources (Cuyahoga County free compost bin, Buy Nothing Cleveland, Cleveland Public Library Tool Library)

### Pass Criteria
Zero recommendations require spending more than $5. Report explicitly quantifies the money saved by zero-waste changes ($X/year). All DIY recipes use ingredients already likely in the household (vinegar, baking soda, old clothing).

---

## Scenario 5: Advanced User Near ZWIA 90% Diversion Target

### Setup
- Household: 2 adults
- Location: Portland, Oregon, USA (urban, excellent zero-waste infrastructure)
- Budget tier: High
- Current habits: Compost (worm bin + outdoor), bulk buying (weekly), reusable everything, cloth rags, shampoo bars, safety razor, 90% second-hand clothing, repair café regular
- Pain points: "I think I'm at about 85% diversion. I want to get to 90%+ and maybe get ZWIA certified."
- Dietary restrictions: Vegan

### User Input
"I'm already pretty committed to zero waste — worm bin, bulk shopping, all the basics. I want to find the last 15% I'm missing and understand what ZWIA certification would look like."

### Expected Sub-skill Invocations
1. sub-profile-intake → Advanced profile; all current habits noted; ZWIA certification intent captured
2. sub-waste-auditor → High scores across board (food=5, packaging=4, textiles=5, e-waste=3, bathroom=4, kitchen=4); gap analysis focuses on e-waste (3/5) and packaging residuals
3. sub-circular-planner → Advanced-level plan: package-free bulk at Alberta Co-op (Portland); advanced root-to-stem techniques; fermentation and preservation for seasonal surplus; focus on e-waste repair pathway
4. sub-improvement-roadmap → Gap closure: e-waste (certified recycler + repair café use for repair vs. replace); residual plastic packaging (switch remaining items to online package-free); ZWIA certification pathway; community leadership opportunities (start a swap event)

### Special Handling
- Audit quickly identifies near-perfect scores; skip lengthy beginner audit questions
- Focus on gap analysis: what's in the remaining ~15% landfill-bound waste?
- ZWIA certification pathway: explain what ZWIA certification involves for households
- Recommend community leadership (running a swap event, starting a repair café chapter)

### Expected Output Contents
- Gap analysis: E-waste residuals (batteries, cables, small appliances) = likely primary remaining gap
- Portland-specific: Free Geek (e-waste + repair), ReBuilding Center, Portland Repair Café
- ZWIA certification pathway explained
- Advanced techniques: fermentation, clothing construction (not just repair), seed saving
- Roadmap: Advanced actions only — no beginner content

### Quality Gate Checks
- [ ] Gate 2: Audit acknowledges existing high scores without re-teaching basics
- [ ] Gate 5: All roadmap actions are advanced-appropriate (not "start composting" for someone who already composted)
- [ ] Gate 6: Portland advanced resources confirmed (Free Geek, Portland Repair Café, Alberta Co-op bulk section)

### Pass Criteria
No beginner advice given. ZWIA 90% certification pathway documented. Gap analysis identifies the specific waste streams preventing 90%+ diversion. Advanced techniques (fermentation, seed saving, clothing construction) included.

---

## Scenario 6: Vegan Household with Dietary Restrictions

### Setup
- Household: 2 adults
- Location: Seattle, Washington, USA
- Budget tier: Medium
- Current habits: Separate recycling; some bulk buying; no composting
- Pain points: "A lot of tofu and plant milk comes in tetrapaks or plastic", "fresh herbs always go bad"
- Dietary restrictions: Vegan (strict — no animal products including beeswax)

### User Input
"We're vegan and want to go zero waste. But a lot of vegan zero-waste advice assumes you can use beeswax wraps or castile soap with animal-derived ingredients. Help us find vegan AND zero-waste options."

### Expected Sub-skill Invocations
1. sub-profile-intake → Vegan restriction captured; beeswax noted as excluded
2. sub-waste-auditor → Tetra Pak packaging noted as recurring waste (low recyclability); herb waste noted
3. sub-circular-planner → Vegan meal plan (plant-based protein: tofu, tempeh, lentils, legumes); silicone wraps or soy wax wraps instead of beeswax; plant-based DIY cleaning (no animal-derived ingredients); herb preservation (freeze in ice cube trays with olive oil)
4. sub-improvement-roadmap → Oat milk making at home (eliminates tetra pak); herb drying/preservation system; vegan zero-waste DIY guides sourced from PlantBasedOnABudget, GoZeroWaste (vegan-tagged)

### Special Handling
- Beeswax wraps EXCLUDED — replace with silicone lids, soy wax wraps, or cotton + soy wax DIY
- All personal care DIY recipes verified vegan (no lanolin, no beeswax, no carmine, no gelatin)
- Tetra Pak handling: Seattle accepts tetrapaks for recycling (verify via WebSearch); if yes, note this; if no, recommend switching to alternative plant milks
- Tofu/tempeh: recommend buying from bulk/deli section at PCC Natural Markets (Seattle) to avoid packaging

### Expected Output Contents
- Silicone lids and beeswax-free soy wax wrap recipe (vegan-certified)
- Plant-based DIY deodorant with carnauba wax instead of beeswax
- PCC Natural Markets Seattle bulk section for tofu, tempeh, nuts
- Oat milk DIY recipe (eliminates 2–3 tetra pak cartons/week)
- Herb preservation: ice cube trays with olive oil; herb drying rack

### Quality Gate Checks
- [ ] Gate 1: Vegan flag captured and propagated to all 3 stages
- [ ] Gate 3: Zero recommendations involve animal-derived ingredients
- [ ] Gate 4: Tetra Pak recyclability cited to Seattle/King County recycling guide
- [ ] Meal plan contains zero animal products

### Pass Criteria
Every DIY recipe, meal plan item, and product recommendation is vegan-verified. Beeswax appears nowhere. Silicone or soy wax substituted in all relevant contexts.

---

## Scenario 7: City with Limited/Broken Recycling Infrastructure

### Setup
- Household: 3 adults
- Location: Jakarta, Indonesia
- Budget tier: Medium
- Current habits: None
- Pain points: "Our recycling bin contents just get mixed with regular trash by the collectors"
- Dietary restrictions: Halal

### User Input
"We live in Jakarta and found out our recycling isn't actually being recycled — it all goes to the same place. We want to reduce waste but the system doesn't support it here."

### Expected Sub-skill Invocations
1. sub-profile-intake → International location; halal dietary restriction; recycling system unreliable
2. sub-waste-auditor → Cannot assume recycling is functional; scores adjusted (packaging score lower because recycling diversion is 0 in practice); source reduction becomes #1 priority
3. sub-circular-planner → Focuses on Refuse + Reduce + Reuse (top of R-hierarchy); Jakarta wet market as package-free produce source (bring own bags); halal root-to-stem meal plan; composting (backyard or bokashi); DIY cleaning products to avoid packaging entirely
4. sub-improvement-roadmap → Source reduction prioritized over recycling (since recycling is non-functional); waste bank (bank sampah) in Jakarta as recycling alternative; Gringgo (Indonesia waste tech platform) for local composting resources

### Special Handling
- Broken recycling flagged explicitly and prominently in audit
- R-Hierarchy reordering: Refuse and Reduce elevated because Recycle is effectively unavailable
- WebSearch: "bank sampah Jakarta" (waste bank program); "kompos Jakarta komunitas" (community composting)
- Halal meal plan: halal-certified ingredients; no pork/alcohol in any recipe or DIY product
- International localization: use kg (metric); reference Indonesian waste context

### Expected Output Contents
- Prominent flag: "Jakarta curbside recycling is non-functional — we prioritize Refuse and Reduce over Recycle"
- Bank Sampah (waste bank) program as community recycling alternative
- Jakarta wet market (Pasar) as package-free source for produce, spices, dried goods
- Halal root-to-stem meal plan (ayam = use bones for stock; tempeh/tahu from bulk if available)
- Bokashi composting (kitchen-appropriate; handles all food including halal meat scraps)

### Quality Gate Checks
- [ ] Gate 2: Audit explicitly notes recycling as non-functional; diversion % recalculated accordingly
- [ ] Gate 3: No recommendation relies on functioning curbside recycling
- [ ] Gate 5: Bank sampah enrollment is a SMART action (Day 30: locate nearest bank sampah at banksampahindonesia.com)
- [ ] Gate 6: At least 3 Jakarta-specific resources (bank sampah directory, pasar wet market, Gringgo app)

### Pass Criteria
Report explicitly acknowledges and accounts for broken recycling infrastructure. All recommendations work without relying on municipal recycling. Halal filter applied throughout meal plan. Indonesian-appropriate resources cited.

---

## Scenario 8: Offline Mode (WebSearch/WebFetch Unavailable)

### Setup
- Household: 2 adults, 1 child
- Location: Chicago, Illinois, USA
- Budget tier: Medium
- Current habits: Compost (municipal), some bulk buying
- WebSearch: UNAVAILABLE (simulated outage)
- WebFetch: UNAVAILABLE (simulated outage)

### User Input
"Help me improve my household's zero-waste practices."

### Expected Behavior

#### Graceful Degradation Protocol
1. Skill detects WebSearch/WebFetch unavailable at Step 1 (after profile intake)
2. Skill displays prominent limitation notice:
   > "Note: Live web search is currently unavailable. All recommendations are based on SECOND-KNOWLEDGE-BRAIN.md (last updated: 2026-06-19). Local resource recommendations for Chicago may not reflect current availability — please verify with local sources. CO2e estimates and framework guidance remain fully accurate."
3. All 4 sub-skills proceed using SECOND-KNOWLEDGE-BRAIN.md exclusively
4. Local resource recommendations use generic fallback (e.g., "Search Earth911.com for Chicago composting sites" rather than a specific URL found via live search)
5. Product alternatives use SECOND-KNOWLEDGE-BRAIN.md alternatives database (Section 3.2)
6. All framework scoring (ZWIA, 5R, LCA) proceeds normally (not web-dependent)

### Expected Output Contents
- Limitation notice present and prominent at top of report
- All 6 waste categories audited using internal MSW benchmarks
- 7-day meal plan generated from internal knowledge (root-to-stem principles)
- DIY alternatives from SECOND-KNOWLEDGE-BRAIN.md (beeswax wraps, cloth rags, DIY cleaner)
- Roadmap uses internal effort/impact data (not live-searched local resource data)
- Generic resource guidance: "Find repair cafés at repaircafe.org/find", "Find bulk stores at Litterless.com"

### Quality Gate Checks
- [ ] Gate 3: Limitation notice present — "local resources may not be current"
- [ ] Gate 4: CO2e estimates still cite named sources from SECOND-KNOWLEDGE-BRAIN.md
- [ ] Gate 6: Resource links use generic directory URLs (repaircafe.org, litterless.com, earth911.com) rather than "confirmed active" claim, with note to verify
- [ ] All framework scoring proceeds normally (not affected by tool availability)

### Pass Criteria
Skill produces a complete, useful Zero-waste Household Report despite tool unavailability. Limitation is clearly disclosed. No false claims about local resource availability. Framework-based guidance is unaffected by the outage.

---

## Test Execution Notes

### How to Run These Tests
1. Invoke `/zero-waste-household-manager` in Claude Code
2. Provide the user input from each scenario
3. Verify the output against Expected Output Contents
4. Check all Quality Gate items
5. Mark Pass/Fail for each gate

### Regression Test Checklist
After any change to main.md or sub-skills, verify:
- [ ] All 7 quality gates still checked before final output
- [ ] All 4 sub-skills still invoked in correct order
- [ ] Dietary restriction filter applied in Scenarios 3, 6, 7
- [ ] Budget filter applied in Scenario 4
- [ ] Graceful degradation triggered in Scenario 8
- [ ] R-Hierarchy ordering (Refuse > Reduce > Reuse > Recycle > Rot) preserved in all outputs
- [ ] LCA evidence cited for all CO2e estimates

---

## Scenario 9: Integration Smoke Test (Phase 5 Cross-Skill Wiring)

### Setup
- Fixture matrix: 7 representative households driven by the standardized Household Profile schema (`schema/household-profile.schema.json`, `schema_version` 1.0.0).
  1. Beginner suburban family (Austin, USA) — generic baseline
  2. Urban solo apartment (New York, USA) — space-constrained
  3. Rural large family, gluten-free (Bozeman, USA) — no bulk stores + dietary restriction
  4. Budget-constrained (Cleveland, USA) — low tier, free-only filter
  5. Advanced vegan (Portland, USA) — near ZWIA 90%, gap analysis
  6. Vegan (Seattle, USA) — animal-product exclusion across all stages
  7. Broken-recycling international (Jakarta, Indonesia) — non-functional municipal recycling + halal
- Offline / deterministic: no WebSearch, WebFetch, crawl4ai, or model run is executed.

### Purpose
Verify that the full 4-stage harness (intake -> audit -> plan -> roadmap) and all 7 quality
gates pass for every fixture, that the standardized Household Profile schema is valid and
cluster-reusable, and that dietary / budget / location filters propagate correctly across
stages (Phase 5 cross-skill wiring).

### User Input
None (automated harness self-test). Run:

```powershell
python tests/smoke_test.py -v
```

### Expected Sub-skill Invocations (simulated)
1. sub-profile-intake -> load fixture, validate against `household-profile.schema.json` (Gate 1)
2. sub-waste-auditor -> compute 6-category scores, kg/year, kg CO2e/year, ZWIA diversion %, top 3 impact (Gate 2, 4)
3. sub-circular-planner -> shopping list, 7-day meal plan, DIY alternatives; budget + dietary filters enforced (Gate 3)
4. sub-improvement-roadmap -> effort/impact matrix, 90-day SMART actions, >= 3 verified community resources (Gate 5, 6)
5. Synthesis -> framework alignment ZWIA / 5R / CE / R-Hierarchy (Gate 7)

### Special Handling
- Vegan fixtures assert NO beeswax / animal-derived ingredients anywhere in the DIY list.
- Budget = low fixtures assert every DIY alternative costs <= $5 and roadmap changes cost <= $10.
- Jakarta fixture asserts `recycling_url` is null (graceful-degradation path) and Refuse/Reduce are prioritized over Recycle.

### Expected Output Contents
- 7 fixtures x 7 quality gates = 49 gate checks, all PASS.
- Exit code 0 from `tests/smoke_test.py`.
- Verbose report prints per-gate PASS/FAIL lines and a summary:
  ```
  Smoke test: 49 gate checks across 7 fixtures
    PASS: 49
    FAIL: 0
  ALL QUALITY GATES PASSED for all fixtures.
  ```

### Quality Gate Checks
- [x] Gate 1: every fixture validates against the Household Profile JSON Schema (draft 2020-12)
- [x] Gate 2: all 6 waste categories scored for every fixture
- [x] Gate 3: every recommendation has a local/online source; budget filter honored (low tier <= $5 DIY)
- [x] Gate 4: CO2e/diversion estimates cite EPA 2022 + IPCC AR6
- [x] Gate 5: all roadmap actions are SMART (specific, measurable, achievable, relevant, time-bound)
- [x] Gate 6: >= 3 verified community resources per fixture
- [x] Gate 7: ZWIA + 5R + CE + R-Hierarchy alignment present in every roadmap

### Pass Criteria
All 49 gate checks pass; `tests/smoke_test.py` exits 0. Vegan and budget filters leak zero
violations. Jakarta fixture exercises the offline/null-URL graceful-degradation path.

### Recorded Result (2026-07-06)
```
Smoke test: 49 gate checks across 7 fixtures
  PASS: 49
  FAIL: 0
ALL QUALITY GATES PASSED for all fixtures.
```
Exit code: 0. Status: PASS.