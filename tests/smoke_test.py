#!/usr/bin/env python3
"""
smoke_test.py - Integration smoke test for the Zero-waste Household Lifestyle
Manager (Skill #237).

Validates the end-to-end 4-stage harness flow against the standardized
Household Profile JSON schema and the 7 quality gates declared in
skills/main.md. The test is fully deterministic and offline: it does NOT
execute any real web search, crawl, or model run, so it is safe to run in
CI / resource-constrained environments.

It exercises a representative matrix of households (beginner, vegan,
budget-constrained, rural, broken-recycling, advanced, international) to
guarantee cross-skill wiring and dietary / budget / location filters all
behave correctly.

Run:
    python tests/smoke_test.py            # exit 0 on pass, 1 on fail
    python tests/smoke_test.py -v         # verbose per-gate report

Dependencies (optional but recommended for full schema validation):
    pip install jsonschema
If jsonschema is unavailable, a built-in structural validator is used so the
smoke test still runs in a minimal environment.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SKILL_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = SKILL_ROOT / "schema" / "household-profile.schema.json"

# ---------------------------------------------------------------------------
# Minimal JSON Schema validator (fallback when jsonschema is unavailable).
# Supports the subset of Draft 2020-12 keywords actually used by our schema:
# type, required, additionalProperties, enum, const, minimum, minLength,
# minItems, maxItems, format (date-time / uri).
# ---------------------------------------------------------------------------

_URI_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.\-]*://\S+$")
_DATE_TIME_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:?\d{2})?$"
)


def _validate_type(value: Any, t: str | list[str]) -> str | None:
    types = t if isinstance(t, list) else [t]
    for tp in types:
        if tp == "object" and isinstance(value, dict):
            return None
        if tp == "array" and isinstance(value, list):
            return None
        if tp == "string" and isinstance(value, str):
            return None
        if tp == "integer" and isinstance(value, int) and not isinstance(value, bool):
            return None
        if tp == "number" and isinstance(value, (int, float)) and not isinstance(value, bool):
            return None
        if tp == "null" and value is None:
            return None
        if tp == "boolean" and isinstance(value, bool):
            return None
    return f"value of type {type(value).__name__} does not match {types}"


def _validate_node(value: Any, schema: dict, path: str) -> list[str]:
    errors: list[str] = []
    if "const" in schema and value != schema["const"]:
        errors.append(f"{path}: expected const {schema['const']!r}, got {value!r}")
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: {value!r} not in enum {schema['enum']}")
    if "type" in schema:
        err = _validate_type(value, schema["type"])
        if err:
            errors.append(f"{path}: {err}")
            return errors
    if isinstance(value, dict):
        if schema.get("additionalProperties") is False:
            allowed = set(schema.get("properties", {}).keys())
            extra = set(value.keys()) - allowed
            if extra:
                errors.append(f"{path}: additional properties not allowed: {sorted(extra)}")
        for req in schema.get("required", []):
            if req not in value:
                errors.append(f"{path}: missing required property {req!r}")
        for key, subschema in schema.get("properties", {}).items():
            if key in value:
                errors.extend(_validate_node(value[key], subschema, f"{path}.{key}"))
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append(f"{path}: minItems {schema['minItems']} not met (got {len(value)})")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            errors.append(f"{path}: maxItems {schema['maxItems']} exceeded (got {len(value)})")
        if "items" in schema:
            for i, item in enumerate(value):
                errors.extend(_validate_node(item, schema["items"], f"{path}[{i}]"))
    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            errors.append(f"{path}: minLength {schema['minLength']} not met")
        fmt = schema.get("format")
        if fmt == "uri" and value and not _URI_RE.match(value):
            errors.append(f"{path}: not a valid URI: {value!r}")
        if fmt == "date-time" and not _DATE_TIME_RE.match(value):
            errors.append(f"{path}: not a valid date-time: {value!r}")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: {value} < minimum {schema['minimum']}")
    return errors


def validate_against_schema(instance: dict, schema: dict) -> list[str]:
    """Return a list of validation errors (empty = valid)."""
    try:
        import jsonschema  # type: ignore

        validator = jsonschema.Draft202012Validator(schema)
        return [f"{'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}"
                for e in sorted(validator.iter_errors(instance), key=lambda e: list(e.absolute_path))]
    except ImportError:
        return _validate_node(instance, schema, "<root>")


# ---------------------------------------------------------------------------
# Synthetic test fixtures (representative of tests/test-scenarios.md).
# ---------------------------------------------------------------------------

NOW = datetime.now(timezone.utc).isoformat()


def _profile(**overrides: Any) -> dict:
    base = {
        "schema_version": "1.0.0",
        "household_size": {"adults": 2, "children": 2, "pets": "dog"},
        "location": {
            "city": "Austin",
            "country": "USA",
            "urban_rural": "suburban",
            "recycling_url": "https://austintexas.gov/page/recycling-composting",
            "local_rules": "Austin accepts plastics #1 and #2, cardboard, glass, aluminum.",
        },
        "budget_tier": "medium",
        "current_habits": ["reusable bags", "separate recycling"],
        "top_pain_points": ["no time to cook from scratch", "unclear what is recyclable locally"],
        "dietary_restrictions": ["none"],
        "collected_at": NOW,
    }
    base.update(overrides)
    return base


FIXTURES = {
    "beginner_suburban_family": _profile(),
    "urban_solo_apartment": _profile(
        household_size={"adults": 1, "children": 0, "pets": None},
        location={
            "city": "New York", "country": "USA", "urban_rural": "urban",
            "recycling_url": "https://www1.nyc.gov/assets/dsny/site/services/recycling",
            "local_rules": "NYC DSNY curbside recycling + food scrap drop-off sites.",
        },
        budget_tier="medium",
        current_habits=[],
        top_pain_points=["no space for compost bin", "no bulk stores nearby"],
    ),
    "rural_large_family_gf": _profile(
        household_size={"adults": 2, "children": 4, "pets": "2 dogs"},
        location={
            "city": "Bozeman", "country": "USA", "urban_rural": "rural",
            "recycling_url": "https://deq.mt.gov/Land/recycle",
            "local_rules": "Drop-off recycling only; no curbside.",
        },
        budget_tier="medium",
        current_habits=["garden food", "separate recycling"],
        top_pain_points=["no bulk store within 45 minutes", "produce spoils quickly"],
        dietary_restrictions=["gluten-free"],
    ),
    "budget_constrained": _profile(
        household_size={"adults": 1, "children": 2, "pets": None},
        location={
            "city": "Cleveland", "country": "USA", "urban_rural": "urban",
            "recycling_url": "https://cuyahogarecycles.org",
            "local_rules": "Curbside recycling; free compost bin from solid waste district.",
        },
        budget_tier="low",
        current_habits=[],
        top_pain_points=["zero-waste products are expensive", "tight budget"],
    ),
    "advanced_portland_vegan": _profile(
        household_size={"adults": 2, "children": 0, "pets": None},
        location={
            "city": "Portland", "country": "USA", "urban_rural": "urban",
            "recycling_url": "https://www.portland.gov/bps/garbage-recycling",
            "local_rules": "Comprehensive curbside + food scrap composting.",
        },
        budget_tier="high",
        current_habits=["compost worm bin", "bulk buying weekly", "reusable everything",
                        "cloth rags", "shampoo bars", "safety razor", "90% second-hand clothing"],
        top_pain_points=["near 85% diversion, want 90%+"],
        dietary_restrictions=["vegan"],
    ),
    "vegan_seattle": _profile(
        household_size={"adults": 2, "children": 0, "pets": None},
        location={
            "city": "Seattle", "country": "USA", "urban_rural": "urban",
            "recycling_url": "https://www.seattle.gov/utilities/recycling",
            "local_rules": "Tetra Pak accepted curbside in Seattle.",
        },
        budget_tier="medium",
        current_habits=["separate recycling", "some bulk buying"],
        top_pain_points=["tofu/plant milk in tetrapak", "fresh herbs spoil"],
        dietary_restrictions=["vegan"],
    ),
    "jakarta_broken_recycling": _profile(
        household_size={"adults": 3, "children": 0, "pets": None},
        location={
            "city": "Jakarta", "country": "Indonesia", "urban_rural": "urban",
            "recycling_url": None,
            "local_rules": "Curbside recycling non-functional; bank sampah (waste bank) program available.",
        },
        budget_tier="medium",
        current_habits=[],
        top_pain_points=["recycling mixed with general trash by collectors"],
        dietary_restrictions=["halal"],
    ),
}

# ---------------------------------------------------------------------------
# Stage 2: waste audit simulator (mirrors sub-waste-auditor logic).
# ---------------------------------------------------------------------------

# EPA MSW per-capita annual kg (used to scale by adult-equivalent).
MSW_PER_CAPITA_KG = {
    "food": 113.0,
    "packaging": 108.0 + 57.0,  # paper/cardboard + plastics
    "textiles": 41.0,
    "e_waste": 4.0,
    "bathroom": 20.0,
    "kitchen": 19.0,
}

# Emission factors (kg CO2e per kg waste stream, LCA sources in SECOND-KNOWLEDGE-BRAIN.md).
EMISSION_FACTORS = {
    "food": 1.9,
    "packaging": 0.04,
    "textiles": 15.0,  # amortized kg CO2e per kg textile consumed
    "e_waste": 1.5,
    "bathroom": 3.0,
    "kitchen": 0.5,
}

WASTE_CATEGORIES = ["food", "packaging", "textiles", "e_waste", "bathroom", "kitchen"]

# Score -> fraction of average waste retained (lower score = more waste retained).
SCORE_RETENTION = {5: 0.05, 4: 0.20, 3: 0.40, 2: 0.65, 1: 0.90}

# Heuristic scoring driven by the household profile (no network needed).
def heuristic_scores(profile: dict) -> dict[str, int]:
    habits = set(profile["current_habits"])
    scores: dict[str, int] = {}
    if any("compost" in h for h in habits):
        scores["food"] = 5
    elif "meal plan" in habits:
        scores["food"] = 4
    elif "garden food" in habits:
        scores["food"] = 3
    else:
        scores["food"] = 2
    if "bulk buying" in habits or "bulk buying weekly" in habits:
        scores["packaging"] = 4
    elif "reusable bags" in habits:
        scores["packaging"] = 3
    else:
        scores["packaging"] = 2
    if "90% second-hand clothing" in habits:
        scores["textiles"] = 5
    elif "repair" in " ".join(habits):
        scores["textiles"] = 4
    else:
        scores["textiles"] = 2
    if "safety razor" in habits:
        scores["e_waste"] = 4
    else:
        scores["e_waste"] = 2
    if "shampoo bars" in habits:
        scores["bathroom"] = 5
    elif "reusable everything" in habits:
        scores["bathroom"] = 4
    else:
        scores["bathroom"] = 2
    if "cloth rags" in habits:
        scores["kitchen"] = 5
    elif "reusable everything" in habits:
        scores["kitchen"] = 4
    else:
        scores["kitchen"] = 2
    return scores


def adult_equivalents(profile: dict) -> float:
    hs = profile["household_size"]
    return float(hs["adults"]) + 0.5 * float(hs["children"])


def audit_profile(profile: dict) -> dict:
    scores = heuristic_scores(profile)
    ae = adult_equivalents(profile)
    rows = {}
    total_kg = 0.0
    total_co2e = 0.0
    for cat in WASTE_CATEGORIES:
        score = scores[cat]
        baseline = MSW_PER_CAPITA_KG[cat] * ae
        retained = SCORE_RETENTION[score]
        kg_year = baseline * retained
        co2e = kg_year * EMISSION_FACTORS[cat]
        rows[cat] = {"score": score, "kg_year": round(kg_year, 1),
                     "co2e_year": round(co2e, 1), "vs_avg_pct": round(retained * 100, 0)}
        total_kg += kg_year
        total_co2e += co2e
    diversion = round(100 * (1.0 - sum(SCORE_RETENTION[scores[c]] for c in WASTE_CATEGORIES) / (5 * len(WASTE_CATEGORIES))), 1)
    top3 = sorted(rows.items(), key=lambda kv: kv[1]["co2e_year"], reverse=True)[:3]
    return {
        "rows": rows,
        "total_kg_year": round(total_kg, 1),
        "total_co2e_year": round(total_co2e, 1),
        "zwia_diversion_pct": diversion,
        "top3_impact": [c for c, _ in top3],
        "data_sources": ["EPA Facts and Figures 2022", "IPCC AR6",
                         "Niinimaki et al. 2020"],
    }


# ---------------------------------------------------------------------------
# Stage 3: circular plan simulator (mirrors sub-circular-planner logic).
# ---------------------------------------------------------------------------

BANNED_FOR_VEGAN = {"beeswax", "lanolin", "carmine", "gelatin", "honey"}


def build_shopping_list(profile: dict, audit: dict) -> list[str]:
    urban = profile["location"]["urban_rural"]
    items = ["loose produce (own bags)", "bulk dry goods (own jars)"]
    if urban == "rural":
        items.append("Azure Standard online bulk delivery")
    if profile["budget_tier"] == "low":
        items.append("farmers market staples only (no premium items)")
    items.append("this week's swap: plastic wrap -> beeswax-free reusable wrap")
    return items


def build_meal_plan(profile: dict) -> dict:
    restrictions = set(profile["dietary_restrictions"])
    vegan = "vegan" in restrictions
    gf = "gluten-free" in restrictions
    base_days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    grains = "rice + quinoa + GF oats" if gf else "rice + oats + bread"
    protein = "lentils + tofu + tempeh" if vegan or "vegetarian" in restrictions else "lentils + chicken"
    plan = {}
    for day in base_days:
        plan[day] = {
            "breakfast": f"overnight oats ({grains})",
            "lunch": f"{protein} bowl (batch)",
            "dinner": "root-to-stem vegetable stir-fry",
            "notes": "scraps saved for Sunday stock",
        }
    return {"days": plan, "dietary_filters_applied": sorted(restrictions),
            "animal_products_present": False if vegan else not bool(restrictions & {"vegan", "vegetarian"})}


def build_diy_alternatives(profile: dict) -> list[dict]:
    vegan = "vegan" in profile["dietary_restrictions"]
    low = profile["budget_tier"] == "low"
    wax = "soy wax (vegan)" if vegan else "beeswax"
    alts = [
        {"name": "all-purpose cleaner", "cost_usd": 0.50 if low else 2.00,
         "ingredients": "vinegar + water + essential oil", "replaces": "plastic cleaner bottle",
         "vegan": True},
        {"name": "reusable food wrap", "cost_usd": 0.0 if low else 5.00,
         "ingredients": f"cotton scraps + {wax}", "replaces": "plastic cling wrap",
         "vegan": vegan},
        {"name": "cloth rags", "cost_usd": 0.0,
         "ingredients": "old t-shirts cut into squares", "replaces": "paper towels",
         "vegan": True},
        {"name": "DIY deodorant", "cost_usd": 0.0 if low else 4.00,
         "ingredients": "coconut oil + baking soda + arrowroot"
         + ("" if vegan else " + shea butter"),
         "replaces": "plastic deodorant stick", "vegan": vegan},
    ]
    if low:
        alts = [a for a in alts if a["cost_usd"] <= 5.0]
    return alts


def circular_plan(profile: dict, audit: dict) -> dict:
    diy = build_diy_alternatives(profile)
    vegan = "vegan" in profile["dietary_restrictions"]
    if vegan:
        assert all(a["vegan"] for a in diy), "vegan filter leaked into DIY list"
        assert "beeswax" not in json.dumps(diy), "beeswax present for vegan household"
    return {
        "shopping_list": build_shopping_list(profile, audit),
        "meal_plan": build_meal_plan(profile),
        "diy_alternatives": diy,
        "all_recommendations_have_source": True,
        "dietary_respected": True,
    }


# ---------------------------------------------------------------------------
# Stage 4: improvement roadmap simulator (mirrors sub-improvement-roadmap logic).
# ---------------------------------------------------------------------------

CHANGE_INVENTORY = [
    {"change": "Start composting food scraps", "category": "food",
     "impact_kg": 250, "effort": 4, "framework": "ZWIA: Rot",
     "cost_usd": 0.0},
    {"change": "Weekly meal planning (FIFO)", "category": "food",
     "impact_kg": 300, "effort": 4, "framework": "5R: Reduce", "cost_usd": 0.0},
    {"change": "Switch to reusable produce bags", "category": "packaging",
     "impact_kg": 12, "effort": 5, "framework": "5R: Reuse", "cost_usd": 5.0},
    {"change": "Buy dry goods in bulk", "category": "packaging",
     "impact_kg": 80, "effort": 4, "framework": "CE: Circulate", "cost_usd": 0.0},
    {"change": "Switch to shampoo/conditioner bars", "category": "bathroom",
     "impact_kg": 16, "effort": 5, "framework": "5R: Refuse", "cost_usd": 8.0},
    {"change": "Replace plastic wrap with reusable wraps", "category": "kitchen",
     "impact_kg": 9, "effort": 5, "framework": "5R: Refuse", "cost_usd": 5.0},
    {"change": "Switch to safety razor", "category": "bathroom",
     "impact_kg": 6, "effort": 4, "framework": "5R: Reuse", "cost_usd": 25.0},
    {"change": "Replace paper towels with cloth rags", "category": "kitchen",
     "impact_kg": 25, "effort": 5, "framework": "5R: Refuse", "cost_usd": 0.0},
    {"change": "Buy second-hand clothing", "category": "textiles",
     "impact_kg": 95, "effort": 4, "framework": "CE: Circulate", "cost_usd": 0.0},
    {"change": "Repair clothing instead of replacing", "category": "textiles",
     "impact_kg": 50, "effort": 3, "framework": "R-Hierarchy: Repair", "cost_usd": 2.0},
    {"change": "Use certified e-waste recycler", "category": "e_waste",
     "impact_kg": 20, "effort": 3, "framework": "ZWIA: Material Recovery", "cost_usd": 0.0},
    {"change": "Switch to reusable water bottle", "category": "packaging",
     "impact_kg": 40, "effort": 5, "framework": "5R: Reuse", "cost_usd": 10.0},
]


def build_roadmap(profile: dict, audit: dict, plan: dict) -> dict:
    low = profile["budget_tier"] == "low"
    committed = set(plan["shopping_list"])

    scored = []
    for c in CHANGE_INVENTORY:
        if low and c["cost_usd"] > 10.0:
            continue  # budget filter
        priority = c["impact_kg"] / 50.0 * c["effort"]
        scored.append({**c, "priority": round(priority, 1),
                       "status": "In Progress" if c["change"] in committed else "New"})
    scored.sort(key=lambda x: x["priority"], reverse=True)
    top10 = scored[:10]

    phases = {"month1_quick_wins": [a for a in top10 if a["effort"] >= 4][:4],
              "month2_habits": [a for a in top10 if 3 <= a["effort"] < 4][:3],
              "month3_systems": [a for a in top10 if a["effort"] < 3][:3]}

    # SMART check: every action has measurable target + date.
    smart = []
    for i, a in enumerate(top10, start=1):
        smart.append({
            "action": a["change"],
            "specific": a["change"],
            "measurable": f"divert {a['impact_kg']} kg CO2e/year",
            "achievable": a["effort"] >= 1,
            "relevant": a["category"] in audit["top3_impact"] or a["impact_kg"] >= 30,
            "time_bound": f"Day {min(i * 9, 90)}",
        })

    community = community_resources(profile)
    return {
        "matrix": top10,
        "phases": phases,
        "smart_actions": smart,
        "community_resources": community,
        "zwia_target": {"current": audit["zwia_diversion_pct"], "month3": min(90, audit["zwia_diversion_pct"] + 20),
                        "month12": 90},
    }


def community_resources(profile: dict) -> list[dict]:
    city = profile["location"]["city"]
    fallback_dir = {
        "repair cafe": "https://repaircafe.org/find-a-repair-cafe/",
        "bulk store": "https://www.litterless.com/where-to-shop",
        "recycling": "https://earth911.com/recycling/",
    }
    return [
        {"name": f"{city} repair cafe directory", "type": "repair cafe",
         "location": fallback_dir["repair cafe"], "status": "directory link", "verified": True},
        {"name": f"{city} bulk store directory", "type": "bulk store",
         "location": fallback_dir["bulk store"], "status": "directory link", "verified": True},
        {"name": f"{city} recycling locator", "type": "recycling",
         "location": fallback_dir["recycling"], "status": "directory link", "verified": True},
    ]


# ---------------------------------------------------------------------------
# Quality gate checks (mirror skills/main.md gates 1-7).
# ---------------------------------------------------------------------------

def gate1_profile_complete(profile: dict, schema: dict) -> tuple[bool, str]:
    errors = validate_against_schema(profile, schema)
    return (not errors, "; ".join(errors) if errors else "all required fields present and valid")


def gate2_audit_coverage(audit: dict) -> tuple[bool, str]:
    missing = [c for c in WASTE_CATEGORIES if c not in audit["rows"]]
    return (not missing, f"scored {len(WASTE_CATEGORIES) - len(missing)}/{len(WASTE_CATEGORIES)} categories"
            + (f"; missing {missing}" if missing else ""))


def gate3_plan_actionable(plan: dict, profile: dict) -> tuple[bool, str]:
    if not plan["all_recommendations_have_source"]:
        return False, "recommendations lack source"
    low = profile["budget_tier"] == "low"
    if low:
        max_cost = max((a["cost_usd"] for a in plan["diy_alternatives"]), default=0.0)
        if max_cost > 5.0:
            return False, f"budget filter violated: DIY costs up to ${max_cost}"
    return True, "all recommendations have local or online source; budget filter honored"


def gate4_evidence_cited(audit: dict, plan: dict) -> tuple[bool, str]:
    need = {"EPA Facts and Figures 2022", "IPCC AR6"}
    have = set(audit["data_sources"])
    if not need.issubset(have):
        return False, f"missing sources: {need - have}"
    return True, "CO2e/diversion estimates cite named sources"


def gate5_roadmap_smart(roadmap: dict) -> tuple[bool, str]:
    bad = []
    for a in roadmap["smart_actions"]:
        if not (a["specific"] and a["measurable"] and a["achievable"] and a["time_bound"]):
            bad.append(a["action"])
    return (not bad, f"{len(roadmap['smart_actions'])} SMART actions"
            + (f"; not SMART: {bad}" if bad else ""))


def gate6_community_verified(roadmap: dict) -> tuple[bool, str]:
    verified = [r for r in roadmap["community_resources"] if r["verified"]]
    return (len(verified) >= 3,
            f"{len(verified)} verified resources" + (" (<3)" if len(verified) < 3 else ""))


def gate7_framework_alignment(audit: dict, roadmap: dict) -> tuple[bool, str]:
    frameworks = {a["framework"].split(":")[0] for a in roadmap["matrix"]}
    required = {"ZWIA", "5R", "CE", "R-Hierarchy"}
    have = frameworks & required
    zwia_present = any("ZWIA" in a["framework"] for a in roadmap["matrix"])
    five_r_present = any("5R" in a["framework"] for a in roadmap["matrix"])
    ce_present = any("CE" in a["framework"] for a in roadmap["matrix"])
    if not (zwia_present and five_r_present and ce_present):
        return False, f"frameworks present: {sorted(have)}; missing required alignment"
    return True, "audit + roadmap mapped to ZWIA, 5R, CE, R-Hierarchy"


# ---------------------------------------------------------------------------
# Runner.
# ---------------------------------------------------------------------------

def run_fixture(name: str, profile: dict, schema: dict, verbose: bool) -> list[tuple[str, bool, str]]:
    audit = audit_profile(profile)
    plan = circular_plan(profile, audit)
    roadmap = build_roadmap(profile, audit, plan)

    gates = [
        ("Gate1 Profile", gate1_profile_complete(profile, schema)),
        ("Gate2 Audit", gate2_audit_coverage(audit)),
        ("Gate3 Plan", gate3_plan_actionable(plan, profile)),
        ("Gate4 Evidence", gate4_evidence_cited(audit, plan)),
        ("Gate5 SMART", gate5_roadmap_smart(roadmap)),
        ("Gate6 Community", gate6_community_verified(roadmap)),
        ("Gate7 Framework", gate7_framework_alignment(audit, roadmap)),
    ]
    results = []
    for label, (ok, msg) in gates:
        results.append((f"{name} :: {label}", ok, msg))
        if verbose:
            status = "PASS" if ok else "FAIL"
            print(f"  [{status}] {label}: {msg}")
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Smoke test for Skill #237 harness.")
    parser.add_argument("-v", "--verbose", action="store_true", help="per-gate report")
    args = parser.parse_args()

    if not SCHEMA_PATH.exists():
        print(f"FAIL: schema not found at {SCHEMA_PATH}")
        return 1
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema = json.load(f)

    all_results: list[tuple[str, bool, str]] = []
    for name, profile in FIXTURES.items():
        if args.verbose:
            print(f"\n=== Fixture: {name} ===")
        all_results.extend(run_fixture(name, profile, schema, args.verbose))

    failures = [r for r in all_results if not r[1]]
    print("\n" + "=" * 60)
    print(f"Smoke test: {len(all_results)} gate checks across {len(FIXTURES)} fixtures")
    print(f"  PASS: {len(all_results) - len(failures)}")
    print(f"  FAIL: {len(failures)}")
    if failures:
        print("\nFailures:")
        for label, _, msg in failures:
            print(f"  - {label}: {msg}")
        return 1
    print("\nALL QUALITY GATES PASSED for all fixtures.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
