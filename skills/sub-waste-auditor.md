---
name: zero-waste-auditor
description: Audit a household's waste streams across 6 categories using the ZWIA hierarchy, compute an annual waste footprint in kg and kg CO2e, identify the top 3 impact areas, and estimate the current ZWIA diversion percentage.
---

## Purpose

Transform self-reported household data into a rigorous, quantified waste audit that reveals where waste is actually generated, how it compares to national averages, and what the environmental impact is in measurable units (kg CO2e/year). The audit grounds all downstream recommendations in evidence — not intuition — by applying ZWIA hierarchy scoring, MSW composition benchmarks (EPA Facts and Figures 2022, Eurostat), and LCA-based emission factors.

---

## Inputs

- Household Profile JSON (output of sub-profile-intake)
- SECOND-KNOWLEDGE-BRAIN.md (MSW composition data, LCA emission factors)
- WebSearch: local recycling facility capabilities and composting programs

---

## Workflow

### Step 1: Establish Waste Category Baselines
Using EPA MSW composition data (US) or Eurostat (EU) or WRAP (UK) benchmarks as appropriate for the user's location, establish the per-capita annual average for each category. Scale by household size.

**US Average per capita per year (EPA 2022):**
| Category | kg/capita/year |
|----------|---------------|
| Food | 113 kg |
| Paper/Cardboard (packaging) | 108 kg |
| Plastics | 57 kg |
| Textiles | 41 kg |
| Electronics (e-waste) | 4 kg |
| Other (bathroom, kitchen consumables) | ~39 kg |

Multiply each by household adult equivalent (children count as 0.5 adult-equivalent for waste purposes).

---

### Step 2: Audit Category 1 — Food Waste
**Ask the user (or estimate from profile):**
- How often does fresh produce go bad before you use it? (Rarely / Sometimes / Often)
- Do you have leftovers you throw away? (Rarely / Sometimes / Often)
- Do you have a compost system? (No / Outdoor bin / Worm bin / Bokashi / Municipal green bin)

**Score against ZWIA hierarchy:**
- 5 = Minimal food waste; all scraps composted; stock made from vegetable trimmings
- 4 = Small amount of waste; all scraps composted
- 3 = Some food waste to landfill; partial composting
- 2 = Moderate food waste to landfill; no composting
- 1 = Significant food waste; no composting; no meal planning

**Emission factor (LCA source: IPCC AR6, EPA):**
- Food to landfill: 1.9 kg CO2e/kg (methane generation)
- Food composted: 0.01 kg CO2e/kg (net)

Estimate annual food waste kg: score → multiplier table
| Score | % of avg food waste retained | kg/year (household of 3) |
|-------|----------------------------|--------------------------|
| 5 | 5% | ~17 kg |
| 4 | 20% | ~68 kg |
| 3 | 40% | ~135 kg |
| 2 | 65% | ~220 kg |
| 1 | 90% | ~305 kg |

---

### Step 3: Audit Category 2 — Packaging Waste
**Ask or estimate:**
- Do you buy items in bulk (dry goods, liquids)? (Never / Sometimes / Often)
- Do you receive items in excess packaging (Amazon, online orders)? (Rarely / Sometimes / Often)
- Do you choose products in glass/metal vs. plastic when available? (Never / Sometimes / Often)

**Score against ZWIA hierarchy:**
- 5 = Bulk-only; minimal packaging; refuses plastic packaging at purchase point
- 4 = Mostly bulk; occasional packaged items; all packaging recycled correctly
- 3 = Mix of bulk and packaged; most packaging recycled
- 2 = Mostly packaged goods; partial recycling
- 1 = All packaged goods; little or no recycling

**Emission factors:**
- Plastic to landfill: 0.04 kg CO2e/kg
- Cardboard recycled: 0.01 kg CO2e/kg net (recycling saves ~1.0 kg CO2e/kg vs. virgin)
- Glass recycled: 0.18 kg CO2e/kg production; recycled saves ~0.3 kg CO2e/kg

---

### Step 4: Audit Category 3 — Textiles
**Ask or estimate:**
- How often do you buy new clothing per year? (< 5 items / 5–15 items / 15+ items)
- What happens to worn-out clothing? (Repair / Donate / Textile recycling / Trash)
- Do you buy second-hand? (Never / Sometimes / Often)

**Score against ZWIA hierarchy:**
- 5 = Buys second-hand only; repairs clothing; donates usable items; textiles recycled
- 4 = Mostly second-hand; donates/recycles
- 3 = Mix of new and second-hand; donates some, some to trash
- 2 = Mostly new purchases; some donation
- 1 = Frequent new purchases; most worn items to trash

**Emission factor (Niinimäki et al., 2020):**
- Average clothing item production: 15–25 kg CO2e per item (cotton t-shirt = 5.5 kg, jeans = 33 kg)
- Extending garment life by 9 months reduces carbon, water, and waste footprints by 20–30%

---

### Step 5: Audit Category 4 — Electronics (E-waste)
**Ask or estimate:**
- How many devices are replaced per year (phones, tablets, laptops)? (0 / 1 / 2+)
- What happens to replaced devices? (Resell / Donate / Manufacturer take-back / Drawer / Trash)
- How are batteries and cables disposed of? (Certified e-waste / Municipal drop-off / Trash)

**Score against ZWIA hierarchy:**
- 5 = Repairs devices; sells/donates working devices; certified e-waste recycling for all
- 4 = Mostly resells/donates; certified e-waste for non-working items
- 3 = Some resale/donation; some drawer accumulation; occasional e-waste drop-off
- 2 = Mostly drawer accumulation or trash
- 1 = Regular disposal of devices to general waste

**Note:** E-waste in landfill releases lead, mercury, cadmium. Per-unit impact is high (smartphone production = ~70 kg CO2e). Even Score 3 (certified recycling) prevents toxic contamination.

---

### Step 6: Audit Category 5 — Bathroom
**Ask or estimate:**
- What personal care products are used weekly? (Rough count: shampoo, conditioner, soap, etc.)
- How many plastic bottles are discarded monthly from the bathroom? (0–2 / 3–6 / 7+)
- Are any zero-waste bathroom alternatives used? (Solid bars / Refillable / DIY / None)
- Menstrual products: disposable or reusable? (if applicable)

**Score against ZWIA hierarchy:**
- 5 = Solid bars or DIY for all; zero bathroom plastic; reusable menstrual products
- 4 = Mostly solid/refillable; 1–2 plastic items/month
- 3 = Mix; 3–6 plastic items/month; some zero-waste alternatives
- 2 = Mostly conventional; 7–10 plastic items/month
- 1 = All conventional; 10+ plastic items/month; no zero-waste practices

**Emission factor:** Plastic personal care packaging ≈ 2–6 kg CO2e/kg plastic (production + disposal)

---

### Step 7: Audit Category 6 — Kitchen Consumables
**Ask or estimate:**
- Do you use paper towels? (Heavy / Moderate / Rarely / Never — use cloth rags)
- Do you use plastic wrap / zip bags? (Regularly / Sometimes / Replaced with alternatives)
- Cleaning products: bottled chemicals or refillable/DIY concentrates?
- Food storage: single-use plastic bags or reusable containers?

**Score against ZWIA hierarchy:**
- 5 = All cloth rags; beeswax wraps; bulk/DIY cleaning concentrates; glass/stainless storage
- 4 = Mostly reusables; occasional single-use
- 3 = Mix; moderate paper towel and plastic wrap use; some reusables
- 2 = Heavy paper towel and plastic bag use; conventional cleaning products
- 1 = Single-use kitchen materials for everything

---

### Step 8: Compute Waste Footprint
For each category:
- Estimate annual waste volume (kg/year) based on score and household size
- Apply emission factor → annual CO2e impact
- Compare to national per-capita benchmark × household size

Compile:
```
WASTE AUDIT RESULTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
| Category | Score | Household kg/yr | vs. Avg | CO2e kg/yr | Top Recommendation |
|----------|-------|----------------|---------|-----------|-------------------|
| Food     | X/5   | X kg           | X% avg  | X kg CO2e | [action]          |
| Packaging| X/5   | X kg           | X% avg  | X kg CO2e | [action]          |
| Textiles | X/5   | X kg           | X% avg  | X kg CO2e | [action]          |
| E-waste  | X/5   | X kg           | X% avg  | X kg CO2e | [action]          |
| Bathroom | X/5   | X kg           | X% avg  | X kg CO2e | [action]          |
| Kitchen  | X/5   | X kg           | X% avg  | X kg CO2e | [action]          |
| TOTAL    | X/5   | X kg/yr        | X% avg  | X kg CO2e |                   |
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ZWIA Diversion Estimate: X% (Target: 90%+)
Top 3 Impact Areas (by CO2e): [1], [2], [3]
Data sources: EPA Facts and Figures 2022, IPCC AR6, Niinimäki et al. 2020
```

---

### Step 9: Present and Confirm
Present the Waste Audit Results to the user. Ask: "Does this seem accurate? Any corrections or additional context?"

Apply corrections. Recompute affected scores and totals. Confirm final audit before proceeding to sub-circular-planner.

---

## Outputs

### Waste Audit Report
Structured report containing:
- Per-category scores (1–5) with ZWIA hierarchy level label
- Estimated annual waste per category (kg/year)
- Comparison to national/regional average (% of average)
- Annual CO2e footprint per category (kg CO2e/year)
- Total waste (kg/year) and total CO2e (kg CO2e/year)
- ZWIA diversion % estimate (how much waste is NOT going to landfill/incineration)
- Top 3 impact areas (categories with highest CO2e, lowest ZWIA score)
- Benchmark citations

---

## Quality Gate

Before passing Waste Audit Report to sub-circular-planner:

- [ ] All 6 waste categories have a score (1–5) — no skipped categories
- [ ] Annual kg estimate present for each category with calculation method stated
- [ ] CO2e total cites at least 2 named sources (e.g., EPA 2022, IPCC AR6)
- [ ] ZWIA diversion % calculated and present
- [ ] Top 3 impact areas identified by CO2e (not just by kg, since CO2e is the decision-relevant metric)
- [ ] User has confirmed the audit summary (or corrections have been applied)
- [ ] Comparison to national/regional benchmark present for at least 4 of 6 categories
