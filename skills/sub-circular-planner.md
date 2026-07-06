---
name: zero-waste-circular-planner
description: Create a practical weekly zero-waste living plan covering a zero-waste shopping list (local bulk/package-free), a root-to-stem meal plan with FIFO storage, and DIY alternatives for bathroom, kitchen, and cleaning products.
---

## Purpose

Transform the Waste Audit's top impact areas into a concrete, immediately executable weekly plan. The circular planner applies the Ellen MacArthur Foundation Circular Economy principles (Eliminate, Circulate, Regenerate) and Bea Johnson's 5R methodology to generate three deliverables: a zero-waste shopping list tied to local stores, a full 7-day meal plan using root-to-stem cooking with zero food waste, and a curated DIY alternatives list for the household's highest-waste product categories.

---

## Inputs

- Waste Audit Report (output of sub-waste-auditor) — especially Top 3 Impact Areas
- Household Profile JSON (output of sub-profile-intake) — location, budget tier, dietary restrictions, current habits
- SECOND-KNOWLEDGE-BRAIN.md — product alternatives database, DIY recipes, local store directory pattern
- WebSearch — local bulk stores, package-free shops, zero-waste grocery options
- WebFetch — GoZeroWaste.com recipes, ZeroWasteHome.com DIY guides

---

## Workflow

### Step 1: Local Zero-waste Resource Mapping
Before planning, map what's locally available — recommendations must be actionable.

**WebSearch queries:**
- "bulk food store [city]"
- "zero waste shop [city]"
- "package-free grocery [city]"
- "refill station shampoo [city]"

Compile a Local Resources Map:
```
LOCAL ZERO-WASTE RESOURCES — [City]
- Bulk stores: [name, address, items available]
- Package-free shops: [name, address]
- Online alternatives (if local unavailable): [URL, ships to location]
- Zero-waste delivery services: [if applicable]
```

**Budget filter:** If budget tier = "low", exclude any store requiring membership fees or premium pricing. Prioritize farmers markets, buy-nothing groups, and library tool-lending programs.

---

### Step 2: Build Zero-waste Shopping List

#### Section A: Produce (Package-free by default)
Use the meal plan (Step 3) to derive a produce list. All produce should be sourced package-free (farmers market, loose produce section, or own bags at supermarket).

Format:
```
PRODUCE LIST
- [item] × [quantity] — Source: [Farmers market / Loose aisle / Local farm CSA]
- Note: Buy [X] extra for stock-making (vegetable scraps = stock base)
```

#### Section B: Bulk Dry Goods
Map the meal plan to bulk aisle requirements (grains, legumes, nuts, spices, sweeteners, oils).

Format:
```
BULK DRY GOODS (bring own jars/bags)
- [item] × [weight] — Available at: [store name]
- [item] × [weight] — Online alternative: [URL] if local unavailable
```

**Budget note:** If budget = "low", prioritize staples (oats, rice, lentils, beans) that can be bought in bulk at very low per-unit cost. Flag premium bulk items (specialty flours, nuts) as optional.

#### Section C: Cleaning & Personal Care Refills
Based on bathroom and kitchen audit scores, list which products need refilling this week.

Format:
```
REFILLS & PACKAGE-FREE PERSONAL CARE
- [product] — Refill at: [store] OR replace with: [zero-waste alternative]
```

#### Section D: Zero-waste Switches (One New Swap Per Week)
Introduce one new zero-waste product swap per week to avoid overwhelm. Select based on Waste Audit top impact areas.

Format:
```
THIS WEEK'S SWAP: [current product] → [zero-waste alternative]
Where to get: [local store / online source]
Estimated CO2e saving: [X kg CO2e/year] (Source: [LCA study])
```

---

### Step 3: Build 7-Day Root-to-Stem Meal Plan

#### Planning Principles
1. **Root-to-stem cooking:** Use all edible parts of every vegetable and fruit (broccoli stems, carrot tops, citrus zest and juice, cauliflower leaves). No part goes to waste.
2. **FIFO (First In, First Out):** Plan meals so the items bought earliest (and those already in the fridge/pantry that are oldest) are consumed first. Check existing pantry/fridge before planning new purchases.
3. **Ingredient overlap:** Each ingredient appears in 2+ dishes during the week. If you buy a head of cabbage, it appears in Monday's stir-fry and Thursday's coleslaw.
4. **Scrap stock:** Collect all vegetable trimmings in a freezer bag throughout the week → make stock on Day 7 or freeze for later.
5. **Batch cooking:** Cook grains (rice, quinoa, lentils) in large batches; use across multiple meals.

**Dietary adaptation:**
- Vegan: All recipes plant-based; protein from legumes, tofu, tempeh
- Vegetarian: Eggs and dairy allowed; no meat/fish
- Gluten-free: Substitute wheat-based grains with rice, quinoa, oats (certified GF)
- Nut allergy: Substitute nut-based alternatives with seed-based (sunflower seeds, pumpkin seeds)
- Halal/Kosher: Flag applicable protein sources; adapt meat-based recipes accordingly

#### 7-Day Meal Plan Template
```
ZERO-WASTE MEAL PLAN — Week of [Date]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Pantry check: [list items already on hand that must be used first]

| Day | Breakfast | Lunch | Dinner | Snack | Zero-waste Notes |
|-----|-----------|-------|--------|-------|-----------------|
| Mon | Overnight oats (bulk oats + pantry fruit) | Lentil soup (batch) | Roasted veg + grain bowl | Apple (loose) | Use carrot tops in soup |
| Tue | Toast (bulk bread) + nut butter | Grain bowl (leftover) | Stir-fry + rice (batch) | Hummus + veg | Broccoli stems in stir-fry |
| Wed | Yogurt + granola | Stir-fry wrap (leftover) | Bean tacos | Citrus | Citrus zest in tacos; juice in dressing |
| Thu | Porridge | Bean soup (from taco leftovers) | Pasta + vegetable sauce | Nuts (bulk) | Pasta water for bread-making |
| Fri | Smoothie (frozen banana scraps) | Pasta leftovers | Homemade pizza | | Cauliflower leaves as pizza topping |
| Sat | Pancakes (bulk flour) | Clean-out-the-fridge salad | Veggie curry | | Use all remaining veg; curry freezes well |
| Sun | Brunch: eggs + hash | Curry leftovers | Stock-making day | | Freeze vegetable scrap stock |

Ingredient Utilization Notes:
- [Vegetable]: Root used in [dish]; leaves/tops used in [dish]; peel saved for stock
- [Citrus]: Zest used in [dish]; juice used in [dish]; skin composted
- Batch cooking: [grain] cooked Sunday for Mon + Tue + Wed meals
- Scrap stock: Collect carrot tops, onion skins, celery leaves, herb stems → Sunday stock
```

**Generate specific recipes** (not templates) when the user has confirmed their dietary preferences and local produce availability. WebFetch GoZeroWaste and ZeroWasteHome for verified zero-waste recipes.

---

### Step 4: DIY Alternatives List

Build the DIY Alternatives List targeting the household's top audit impact categories (bathroom, kitchen, cleaning). For each alternative:
- Provide the full ingredient list (all available in bulk or package-free)
- Provide step-by-step instructions (max 5 steps)
- Cite the source (GoZeroWaste, ZeroWasteHome, peer-reviewed recipe validation where possible)
- State the estimated CO2e or plastic saving

**Budget tier filtering:**
- Low: Free or $0–5 total ingredient cost
- Medium: Up to $20 ingredient cost (amortizes over many uses)
- High: All options including starter kits and equipment

#### Bathroom DIY Alternatives (select top 3 for user's audit gaps)

**Option A — DIY All-Purpose Cleaner** (Budget: Low)
- Ingredients: 1 cup white vinegar, 1 cup water, 15 drops essential oil (optional)
- Steps: (1) Combine in reusable glass spray bottle. (2) Shake before use. (3) Spray and wipe.
- Replaces: Plastic bottle of commercial all-purpose cleaner
- Saving: ~4 plastic bottles/year avoided. Source: GoZeroWaste.com

**Option B — DIY Beeswax Wraps** (Budget: Medium)
- Ingredients: Cotton fabric scraps, beeswax pellets (bulk), jojoba oil, pine resin
- Steps: (1) Lay fabric on parchment paper. (2) Sprinkle beeswax. (3) Iron through parchment. (4) Spread evenly. (5) Shape while warm; cool.
- Replaces: Plastic cling wrap
- Saving: 1 roll plastic wrap (~4 kg CO2e/year) per household. Source: ZeroWasteHome.com

**Option C — DIY Solid Dish Soap** (Budget: Medium)
- Ingredients: Castile soap bar (package-free), coconut oil, essential oils
- Steps: Grate castile bar, mix with oil, mold and cure 4 weeks
- Replaces: Dish soap in plastic bottle
- Saving: ~6 plastic bottles/year avoided

**Option D — DIY Natural Deodorant** (Budget: Medium)
- Ingredients: 3 tbsp coconut oil, 3 tbsp shea butter, 3 tbsp baking soda, 2 tbsp arrowroot
- Steps: (1) Melt fats. (2) Mix dry ingredients. (3) Combine. (4) Pour into tin or push-up tube. (5) Refrigerate 1 hour.
- Replaces: Plastic deodorant stick
- Saving: ~2 plastic deodorant containers/year avoided

**Option E — Cloth Napkins/Cloth Rags** (Budget: Low — from textile scraps)
- Ingredients: Old t-shirts or tea towels cut into squares; serge or pink-pinking-shear edges
- Steps: Cut. Use. Wash. Repeat.
- Replaces: Paper towels
- Saving: Average US household uses 1.5 rolls/week = 78 rolls/year. Cloth rags replace 90% of paper towel use.

#### Kitchen & Cleaning DIY Alternatives (select top 3)

**Option F — DIY Laundry Detergent** (Budget: Low)
- Ingredients: 1 cup washing soda, 1 cup baking soda, ½ cup castile soap grated
- Replaces: Plastic laundry detergent jug
- Saving: ~10 plastic jugs/year avoided

**Option G — DIY Dish Scrub** (Budget: Low)
- Ingredients: Loofah slices (grow your own or buy package-free), coconut coir scrubbers
- Replaces: Plastic dish sponge (which sheds microplastics)
- Saving: Prevents microplastic shed; ~10 plastic sponges/year

---

### Step 5: Compile and Present the Weekly Circular Living Plan

Assemble all three sections into the Weekly Circular Living Plan. Present to user. Offer adjustments for:
- Dietary preferences not accommodated
- Local stores not found → switch to online alternatives
- Budget tier adjustments

---

## Outputs

### Weekly Circular Living Plan
Three-section document:
1. **Section A — Zero-waste Shopping List** (local sources mapped; budget-filtered; one new weekly swap)
2. **Section B — Zero-waste Meal Plan** (7-day root-to-stem, FIFO, batch-cooking; dietary-restriction-compliant)
3. **Section C — DIY Alternatives List** (3 bathroom + 3 kitchen/cleaning alternatives; sourced instructions; CO2e savings stated)

---

## Quality Gate

Before passing Weekly Circular Living Plan to sub-improvement-roadmap:

- [ ] All items in shopping list have a confirmed local source OR verified online alternative
- [ ] Meal plan covers all 7 days with no uncovered meals
- [ ] Every ingredient in the meal plan appears in at least 2 dishes OR is planned for stock
- [ ] FIFO rule applied: existing pantry/fridge items used before new purchases where stated
- [ ] At least 3 DIY bathroom alternatives provided (sourced)
- [ ] At least 3 DIY kitchen/cleaning alternatives provided (sourced)
- [ ] All DIY recipes are within user's budget tier
- [ ] Dietary restrictions respected throughout (zero exceptions)
- [ ] CO2e saving cited for at least 3 recommendations (with LCA source)
