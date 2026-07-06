---
name: zero-waste-profile-intake
description: Collect a complete household profile — size, location, current waste habits, budget, dietary restrictions, and local recycling rules — to personalize all downstream zero-waste recommendations.
---

## Purpose

Gather all household-specific data required to make the zero-waste audit and plan genuinely personalized. Generic zero-waste advice fails when it ignores household size, local recycling infrastructure, budget constraints, and dietary realities. This sub-skill eliminates that problem by conducting a structured intake Q&A and validating the results before passing the profile downstream.

---

## Inputs

- User conversation (chat Q&A, or pre-filled profile if returning user)
- Optional: previous session profile (if resuming a prior plan)

---

## Workflow

### Step 1: Greet and Set Context
Introduce the intake process in 2 sentences. Explain that the 6-question intake takes 3–5 minutes and enables a fully personalized plan.

Example opener:
> "To build your personalized zero-waste plan, I need to understand your household's specific situation. I'll ask 6 quick questions — most answers are one sentence. Ready?"

---

### Step 2: Collect Household Composition
**Ask:** "How many people live in your household? (Adults and children separately, please.)"

Capture:
- `adults`: integer
- `children`: integer (0 if none)
- `pets`: (yes/no, type if yes — pets generate waste too)

**Why it matters:** Household size scales all waste estimates and determines which DIY alternatives are practical (a household of 1 may not need bulk quantities of DIY cleaning products).

---

### Step 3: Collect Location
**Ask:** "What city and country do you live in? (I'll use this to find your local recycling rules and zero-waste shops.)"

Capture:
- `city`: string
- `country`: string
- `urban_rural`: infer from city population or ask if unclear ("Are you in a city center, suburb, or rural area?")

**Action:** Immediately run WebSearch: "[city] recycling guide municipal waste" to locate the official local recycling rules URL. Store URL in profile as `recycling_url`.

If location not found (small town, village): ask for nearest major city. Flag that recommendations will use the nearest major city's infrastructure as a proxy.

---

### Step 4: Assess Budget
**Ask:** "How would you describe your budget for zero-waste changes? (Low = free/near-free only; Medium = willing to invest in quality reusables up to $50; High = happy to invest in systems like composters, refill subscriptions, etc.)"

Capture:
- `budget_tier`: "low" | "medium" | "high"

**Downstream effect:**
- Low: DIY-first; no premium product recommendations; library/swap events only
- Medium: Quality reusables recommended (stainless steel bottles, glass containers, worm bin)
- High: Full system recommendations (in-home composter, water filter, refill delivery services)

---

### Step 5: Inventory Current Zero-waste Habits
**Ask:** "Which of these zero-waste practices do you already do? (Check all that apply, or say 'none' or describe your own.)"

Present checklist:
- [ ] Compost food scraps
- [ ] Buy some items in bulk (dry goods, liquids)
- [ ] Use reusable bags consistently
- [ ] Have reusable water bottle/coffee cup
- [ ] Meal plan to reduce food waste
- [ ] Separate recycling from general waste
- [ ] Repair clothing or items before replacing
- [ ] None of the above

Capture as: `current_habits`: list of checked items

---

### Step 6: Capture Pain Points and Dietary Restrictions
**Ask two parts:**

Part A: "What's the biggest challenge you face with reducing waste? (E.g., 'no bulk stores nearby', 'not enough time to cook from scratch', 'family members won't cooperate', 'don't know what's actually recyclable')"

Capture: `top_pain_points`: free text (up to 3 items)

Part B: "Any dietary restrictions I should know about for meal planning? (E.g., vegan, vegetarian, gluten-free, nut allergy, halal, kosher, or 'none')"

Capture: `dietary_restrictions`: list

---

### Step 7: Validate and Present Profile Summary
Compile all collected data into the Household Profile JSON and present it to the user for confirmation:

```
HOUSEHOLD PROFILE
━━━━━━━━━━━━━━━━━━━━━
Household: [X adults, Y children, pets: Z]
Location: [City, Country] ([urban/suburban/rural])
Local recycling guide: [URL or "Searching..."]
Budget tier: [low/medium/high]
Current practices: [list]
Pain points: [list]
Dietary restrictions: [list]
━━━━━━━━━━━━━━━━━━━━━
Does this look right? Any corrections before we proceed?
```

Wait for user confirmation. Apply corrections if requested. Re-present until confirmed.

---

### Step 8: Retrieve Local Recycling Rules
Using the `recycling_url` found in Step 3, fetch and summarize the key local recycling rules:
- What goes in recycling bin (by material)
- What is NOT accepted in curbside recycling
- Composting/organic waste programs available
- Special disposal options (e-waste, textiles, hazardous waste)
- Bulk/package-free stores in the area (WebSearch: "bulk store zero waste [city]")

Store this as `local_rules` summary (300 words max) in the profile.

---

## Outputs

### Household Profile JSON
```json
{
  "household_size": {
    "adults": 2,
    "children": 1,
    "pets": "cat"
  },
  "location": {
    "city": "Austin",
    "country": "USA",
    "urban_rural": "suburban",
    "recycling_url": "https://austintexas.gov/page/recycling-composting",
    "local_rules": "Austin accepts plastics #1 and #2, cardboard, glass, aluminum. No plastic bags in curbside. City-operated composting drop-off at 2 locations. E-waste accepted at city household hazardous waste center."
  },
  "budget_tier": "medium",
  "current_habits": ["reusable bags", "separate recycling"],
  "top_pain_points": ["no time to cook from scratch", "unclear what's recyclable locally"],
  "dietary_restrictions": ["none"]
}
```

---

## Quality Gate

Before passing the Household Profile to sub-waste-auditor, verify:

- [ ] All 6 data fields populated (no nulls except where explicitly "none")
- [ ] Location resolved to a city with a retrievable recycling guide URL (or flagged as unavailable with nearest major city substituted)
- [ ] Budget tier is one of: "low" | "medium" | "high"
- [ ] User has confirmed the profile summary
- [ ] Local recycling rules summary is present (minimum: recycling bin rules + composting availability)

If any check fails: re-prompt for the missing field before proceeding.
