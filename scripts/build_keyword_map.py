#!/usr/bin/env python3
"""Generates src/data/keyword_map.json with exactly 1,213 anti-cannibalized entries:
13 Pillar Hubs + 1,000 Informational SEO Articles + 200 Exclusive Transactional Amazon Pages."""
from __future__ import annotations
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "src/data"

CATEGORIES = json.loads((DATA / "categories.json").read_text())
VEHICLES = json.loads((DATA / "vehicles.json").read_text())
CITIES = json.loads((DATA / "cities.json").read_text())
NETWORKS = json.loads((DATA / "networks.json").read_text())
PRODUCTS = json.loads((DATA / "amazon-products.json").read_text())

BEVS = [v for v in VEHICLES if v["powertrain"] == "BEV"]
PHEVS = [v for v in VEHICLES if v["powertrain"] == "PHEV"]
PROD_IDS = {p["id"] for p in PRODUCTS}

def unique_models(vlist):
    seen = set()
    out = []
    for v in vlist:
        key = (v["make"], "Bolt" if "Bolt" in v["model"] else v["model"])
        if key not in seen:
            seen.add(key)
            out.append(v)
    return out

UNIQ_BEVS = unique_models(BEVS)
UNIQ_PHEVS = unique_models(PHEVS)

entries = []
seen_slugs = set()
seen_keywords = set()

def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def add_entry(
    slug: str,
    pillar: str,
    is_pillar: bool,
    is_transactional: bool,
    primary_kw: str,
    intent: str,
    title: str,
    angle: str,
    prod_ids: list[str],
    vehicle_slug: str | None = None,
    city_slug: str | None = None,
    network_slug: str | None = None,
):
    s = slugify(slug)
    kw = " ".join(primary_kw.lower().split())
    assert s not in seen_slugs, f"Duplicate slug: {s}"
    assert kw not in seen_keywords, f"Duplicate primaryKeyword: {kw}"
    seen_slugs.add(s)
    seen_keywords.add(kw)

    valid_prods = [p for p in prod_ids if p in PROD_IDS]
    needed = 4 if is_transactional else 2
    for fallback in [
        "lectron-level-1-2-portable-j1772-40a",
        "lectron-vortex-nacs-to-ccs1",
        "lectron-tesla-to-j1772-48a",
        "noco-boost-gb40-jump-starter",
        "fanttik-x8-apex-tire-inflator",
        "ev-j1772-extension-cable-20ft",
    ]:
        if len(valid_prods) >= needed:
            break
        if fallback not in valid_prods:
            valid_prods.append(fallback)

    path = f"/{pillar}/" if is_pillar else f"/{pillar}/{s}/"
    entries.append({
        "slug": s,
        "pillar": pillar,
        "path": path,
        "isPillar": is_pillar,
        "isTransactional": is_transactional,
        "primaryKeyword": kw,
        "intent": intent,
        "targetTitle": title[:72] if len(title) > 72 else title,
        "angleBrief": angle,
        "vehicleSlug": vehicle_slug,
        "citySlug": city_slug,
        "networkSlug": network_slug,
        "suggestedProductIds": valid_prods[:6],
        "relatedPaths": [],
    })

# 0. 13 PILLAR HUBS
HUB_PRODS = {
    "ev-cost-per-mile-by-model": ["lectron-level-1-2-portable-j1772-40a", "lectron-vortex-nacs-to-ccs1", "fanttik-x8-apex-tire-inflator"],
    "phev-electric-vs-gas-costs": ["schumacher-sc1455-level1-2", "lectron-15a-level1-j1772-budget", "lectron-tesla-to-j1772-48a"],
    "city-ev-charging-costs": ["j-plus-booster-2-portable-evse", "lectron-vortex-nacs-to-ccs1", "ev-j1772-extension-cable-20ft"],
    "apartment-ev-charging-guides": ["lectron-level-1-2-portable-j1772-40a", "ev-j1772-extension-cable-20ft", "nacs-charger-lock-ring-2pk"],
    "public-charging-networks-and-memberships": ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "j1772-to-nacs-lock-combo"],
    "home-vs-public-charging-comparisons": ["chargepoint-home-flex-nema-14-50", "emporia-level-2-ev-charger-48a", "lectron-level-1-2-portable-j1772-40a"],
    "ev-charging-efficiency-and-kwh-math": ["obdlink-cx-obd2-abrp-scanner", "fanttik-x8-apex-tire-inflator", "kill-a-watt-120v-ev-meter"],
    "ev-connector-standards-and-compatibility": ["lectron-vortex-nacs-to-ccs1", "lectron-tesla-to-j1772-48a", "splitvolt-nema-14-30-ev-charger"],
    "ev-charging-rebates-and-incentives": ["chargepoint-home-flex-nema-14-50", "emporia-level-2-ev-charger-48a", "grizzl-e-classic-nema-14-50"],
    "portable-ev-chargers": ["lectron-level-1-2-portable-j1772-40a", "lectron-level-1-2-portable-nacs", "j-plus-booster-2-portable-evse", "dewalt-portable-ev-charger-32a", "grizzl-e-mini-connect-40a"],
    "nacs-and-j1772-charging-adapters": ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "lectron-tesla-to-j1772-48a", "j1772-to-nacs-lock-combo", "nema-14-30-to-14-50-ev-adapter"],
    "level-2-chargers-and-extension-cables": ["chargepoint-home-flex-nema-14-50", "emporia-level-2-ev-charger-48a", "grizzl-e-classic-nema-14-50", "ev-j1772-extension-cable-20ft", "ev-charger-lockbox-steel-outdoor"],
    "ev-apartment-and-road-trip-accessories": ["noco-boost-gb40-jump-starter", "fanttik-x8-apex-tire-inflator", "obdlink-cx-obd2-abrp-scanner", "magnetic-ev-charge-port-cover", "fireproof-ev-cable-storage-bag"],
}

for cat in CATEGORIES:
    s = cat["slug"]
    is_tr = cat["group"] == "transactional"
    add_entry(
        slug=s,
        pillar=s,
        is_pillar=True,
        is_transactional=is_tr,
        primary_kw=cat["name"].lower(),
        intent="pillar-hub",
        title=f"{cat['name']}: Complete US Guide & Cost Benchmarks",
        angle=f"Comprehensive pillar hub introducing {cat['name']} for US EV and PHEV apartment and home drivers, linking to calculators and cluster guides.",
        prod_ids=HUB_PRODS[s],
    )

# 1. SILO 1: ev-cost-per-mile-by-model (140 articles = 70 BEVs x 2 disjoint angles)
for v in BEVS:
    add_entry(
        slug=f"{v['slug']}-cost-per-mile",
        pillar="ev-cost-per-mile-by-model",
        is_pillar=False,
        is_transactional=False,
        primary_kw=f"{v['name'].lower()} cost per mile",
        intent="model-cost-per-mile",
        title=f"{v['name']} Cost Per Mile & Monthly Charging Spend",
        angle=f"Calculate exact cost per mile and monthly charging bill for the {v['name']} ({v['epaMiPerKwh']} mi/kWh, {v['usableKwh']} kWh pack) across home TOU, apartment L2, and public DCFC.",
        prod_ids=v["compatibleProductIds"],
        vehicle_slug=v["slug"],
    )
    add_entry(
        slug=f"{v['slug']}-fast-charging-cost",
        pillar="ev-cost-per-mile-by-model",
        is_pillar=False,
        is_transactional=False,
        primary_kw=f"{v['name'].lower()} fast charging cost",
        intent="model-dcfc-session-cost",
        title=f"{v['name']} 20%–80% Public Fast Charging Cost",
        angle=f"Analyze 20%–80% DC fast charging session cost ({v['charge20To80Kwh']} kWh added at up to {v['maxDcKw']} kW), Supercharger/EA rates, and winter range impact for the {v['name']}.",
        prod_ids=v["compatibleProductIds"],
        vehicle_slug=v["slug"],
    )

# 2. SILO 2: phev-electric-vs-gas-costs (100 articles = 15 PHEVs x 5 angles (75) + 25 scenario guides)
PHEV_ANGLES = [
    ("electric-vs-gas-cost", "electric vs gas cost per mile", "model-phev-ev-vs-gas", "{name}: Electric vs. Gas Cost Per Mile Break-Even", "Compare electric-mode cost per mile vs. {mpg} MPG hybrid gasoline operation for the {name}, solving the exact $/kWh ceiling where gas becomes cheaper."),
    ("public-charging-worth-it", "is public charging worth it for", "model-phev-public-roi", "Is Public Charging Worth It for a {name}?", "Analyze whether paid public Level 2 stations ($0.25–$0.49/kWh) or hourly parking fees beat filling the gas tank on a {name}."),
    ("apartment-charging-cost", "charging {short} in an apartment", "model-phev-apartment", "Charging a {name} in an Apartment Without a Garage", "How apartment renters maximize the {erange}-mile electric range of a {name} using workplace L2, 120V outlets, or shared garage charging."),
    ("level-1-vs-level-2-charge-time", "{short} level 1 vs level 2 charging cost", "model-phev-l1-vs-l2", "{name} Level 1 (120V) vs. Level 2 (240V) Time & Cost", "Compare 120V wall outlet charging losses (15%) against {ac} kW Level 2 charging speed and monthly dollar impact for a {name} ({kwh} kWh usable)."),
    ("monthly-fuel-and-electricity-budget", "{short} monthly electricity and gas cost", "model-phev-monthly-budget", "{name} Monthly Electric + Gas Budget by EV Share", "Model total monthly driving spend across 25%, 50%, 75%, and 90% electric-mode splits at 1,000 miles/month for the {name}."),
]
for v in PHEVS:
    for sfx, kw_tpl, intent, title_tpl, angle_tpl in PHEV_ANGLES:
        short = v["model"]
        add_entry(
            slug=f"{v['slug']}-{sfx}",
            pillar="phev-electric-vs-gas-costs",
            is_pillar=False,
            is_transactional=False,
            primary_kw=f"{v['name'].lower()} {sfx.replace('-', ' ')}",
            intent=intent,
            title=title_tpl.format(name=v["name"], short=short),
            angle=angle_tpl.format(name=v["name"], mpg=v["phevHybridMpg"], erange=v["phevElectricRangeMi"], ac=v["maxAcKw"], kwh=v["usableKwh"]),
            prod_ids=v["compatibleProductIds"],
            vehicle_slug=v["slug"],
        )

PHEV_SCENARIOS = [
    ("phev-public-charging-break-even-formula", "phev public charging break even formula", "How to Calculate the Exact $/kWh Break-Even for Any PHEV"),
    ("why-phevs-cannot-use-dc-fast-chargers", "why phevs cannot use dc fast chargers", "Why Most PHEVs Skip DC Fast Charging & Charge Slowly on L2"),
    ("phev-hourly-public-charging-trap", "phev hourly public charging cost trap", "Why Hourly Level 2 Station Fees Cost PHEV Drivers 2x Gas"),
    ("phev-120v-apartment-outlet-math", "phev 120v apartment outlet charging math", "Can a 120V Outlet Keep a 40-Mile PHEV 100% Electric?"),
    ("phev-winter-gas-engine-kicks-in-cost", "phev winter cold engine gas cost", "PHEV Winter Cost Penalty: Why Cold Weather Forces Gas Mode"),
    ("phev-25-percent-vs-80-percent-electric-split", "phev 25 vs 80 percent electric mode cost", "PHEV Monthly Cost: 25% Electric Commuter vs. 80% Electric"),
    ("phev-never-plugged-in-mpg-cost", "phev driving without plugging in cost", "What a Plug-In Hybrid Costs Per Mile If You Never Plug In"),
    ("phev-free-workplace-charging-savings", "phev free workplace charging savings", "How Free Office Level 2 Turns a PHEV Into an $18/Month Car"),
    ("phev-california-electric-rates-vs-gas", "phev california electricity vs gas cost", "California PHEV Math: $0.38/kWh PG&E vs. $4.80/Gal Gasoline"),
    ("phev-texas-off-peak-vs-cheap-gas", "phev texas electricity vs cheap gas cost", "Texas PHEV Math: $0.13/kWh Off-Peak vs. $2.90/Gal Gas"),
    ("phev-new-york-apartment-charging-math", "phev new york apartment charging cost", "NYC & Northeast PHEV Math: ConEd Rates vs. Local Gas"),
    ("phev-vs-standard-hybrid-5-year-energy-cost", "phev vs regular hybrid 5 year energy cost", "PHEV vs. 48 MPG Standard Hybrid: 5-Year Apartment Energy Math"),
    ("phev-vs-full-bev-for-apartment-renters", "phev vs bev for apartment renters cost", "PHEV vs. Full BEV for Renters Without Home Charging Access"),
    ("phev-3-3kw-vs-6-6kw-onboard-charger-cost", "phev 3.3 kw vs 6.6 kw charger cost", "3.3 kW vs. 6.6 kW Onboard PHEV Chargers on Per-Hour Stations"),
    ("phev-daily-commute-20-miles-electric-cost", "phev 20 mile daily commute cost", "20-Mile Daily Apartment Commute: PHEV Electric vs. Gas Spend"),
    ("phev-daily-commute-50-miles-cost", "phev 50 mile daily commute cost", "50-Mile Daily Commute in a PHEV: Blended Electric + Gas Cost"),
    ("phev-highway-road-trip-fuel-cost", "phev highway road trip cost", "Highway Road Trips in a PHEV: Why Gas Beats Paid L2 Detours"),
    ("phev-extension-cord-safety-at-apartments", "phev 120v extension cord voltage loss", "120V Extension Cord Losses and Safety Rules for PHEV Renters"),
    ("phev-shared-garage-flat-fee-worth-it", "phev apartment flat charging fee worth it", "When an Apartment's $35/Month Charging Fee Pays Off for PHEVs"),
    ("phev-battery-degradation-and-kwh-drop", "phev battery capacity and charging cost", "How Small PHEV Batteries Cycle Faster & What That Costs"),
    ("phev-grocery-store-charging-economics", "phev grocery store charging worth it", "Is 45 Minutes of Grocery Level 2 Worth Plugging In a PHEV?"),
    ("phev-hotel-destination-charging-with-adapter", "phev hotel tesla destination charger adapter", "Using Tesla Destination Chargers on PHEV Road Trips ($0/Night)"),
    ("phev-suv-vs-sedan-cost-per-mile", "phev suv vs sedan cost per mile", "PHEV Crossover vs. PHEV Sedan: Real kWh/100 Mi Gap"),
    ("phev-2026-utility-tou-rate-savings", "phev utility time of use savings", "Programming a PHEV Charge Timer for Midnight TOU Utility Rates"),
    ("phev-state-registration-fees-vs-fuel-savings", "phev state registration fee vs fuel savings", "Do State PHEV Registration Surcharges Wipe Out Plug-In Savings?"),
]
for slug, kw, title in PHEV_SCENARIOS:
    add_entry(
        slug=slug,
        pillar="phev-electric-vs-gas-costs",
        is_pillar=False,
        is_transactional=False,
        primary_kw=kw,
        intent="phev-scenario-analysis",
        title=title,
        angle=f"Detailed quantitative US PHEV analysis covering {kw}, comparing wall-drawn kWh cost against regional gasoline prices.",
        prod_ids=["schumacher-sc1455-level1-2", "lectron-15a-level1-j1772-budget", "lectron-tesla-to-j1772-48a"],
    )

# 3. SILO 3: city-ev-charging-costs (150 articles = 150 US cities)
for c in CITIES:
    add_entry(
        slug=f"{c['slug']}-ev-charging-cost",
        pillar="city-ev-charging-costs",
        is_pillar=False,
        is_transactional=False,
        primary_kw=f"ev charging cost {c['city'].lower()} {c['stateCode'].lower()}",
        intent="city-charging-cost",
        title=f"EV Charging Cost in {c['city']}, {c['stateCode']}: Home vs. Public",
        angle=f"Local {c['city']}, {c['stateCode']} EV & PHEV charging cost breakdown using {c['utilityName']} rates (${c['residentialRateKwh']}/kWh res, ${c['touOffPeakRateKwh']}/kWh TOU, ${c['apartmentL2RateKwh']}/kWh apt L2, ${c['publicDcfcRateKwh']}/kWh DCFC) vs ${c['localGasPriceGal']}/gal gas and local Right-to-Charge rules.",
        prod_ids=["lectron-level-1-2-portable-j1772-40a", "lectron-vortex-nacs-to-ccs1", "j1772-to-nacs-lock-combo"],
        city_slug=c["slug"],
    )

# 4. SILO 4: apartment-ev-charging-guides (120 articles)
APT_TOPICS = [
    ("owning-an-ev-in-an-apartment-without-home-charging", "owning an ev in an apartment without home charging", "Owning an EV in an Apartment Without a Charger: Cost Playbook"),
    ("weekly-public-charging-routine-for-renters", "weekly public ev charging routine apartment", "Weekly Public EV Charging Routine for US Apartment Renters"),
    ("how-to-ask-apartment-landlord-for-ev-outlet", "how to ask landlord for ev charging outlet", "How to Ask Your Apartment Landlord for an EV Charging Outlet"),
    ("hoa-condo-right-to-charge-request-guide", "hoa condo right to charge request guide", "HOA & Condo Right-to-Charge Request Guide & Cost Breakdown"),
    ("apartment-shared-garage-ev-charging-etiquette-and-fees", "apartment shared garage ev charging fees", "Apartment Shared Garage EV Charging: kWh Markup & Idle Fees"),
    ("curbside-street-ev-charging-cost-guide", "curbside street ev charging cost", "Curbside Pole EV Charging for Street-Parked Apartment Drivers"),
    ("charging-an-ev-at-work-cost-and-etiquette", "charging an ev at work cost", "Workplace EV Charging Math: How Office L2 Replaces a Garage"),
    ("grocery-store-ev-charging-while-shopping", "grocery store ev charging cost", "Grocery Store & Retail Plaza Charging: Best L2 vs. DCFC Mix"),
    ("apartment-120v-outlet-trickle-charging-cost", "apartment 120v outlet trickle charging cost", "Using a 120V Apartment Garage Outlet: Speed, Losses & Cost"),
    ("negotiating-flat-monthly-ev-charging-fee-with-landlord", "negotiating flat ev charging fee with landlord", "Fair Monthly EV Electricity Reimbursement Math for Landlords"),
    ("apartment-xeal-and-evercharge-pricing-explained", "xeal and evercharge apartment ev pricing", "How Xeal & EverCharge Submetered Apartment Chargers Bill kWh"),
    ("apartment-chargepoint-shared-pricing-guide", "apartment chargepoint shared charger cost", "ChargePoint Shared Apartment Garage Pricing & Access Tips"),
    ("apartment-blink-shared-charger-cost-guide", "apartment blink charger cost guide", "Blink Apartment Garage Charging Fees & Member Rate Savings"),
    ("orange-outlet-and-pando-electric-apartment-guide", "low power apartment ev outlet cost", "Smart Low-Power 20A Apartment Outlets (Orange & Pando Math)"),
    ("15-mile-daily-commute-apartment-ev-cost", "15 mile daily commute apartment ev cost", "15-Mile Daily Commute: Apartment EV Monthly Charging Budget"),
    ("30-mile-daily-commute-apartment-ev-cost", "30 mile daily commute apartment ev cost", "30-Mile Daily Commute: Apartment Public Charging Cost Plan"),
    ("50-mile-daily-commute-apartment-ev-cost", "50 mile daily commute apartment ev cost", "50-Mile Daily Commute Without Home Charging: Real Monthly Cost"),
    ("75-mile-daily-commute-apartment-ev-cost", "75 mile daily commute apartment ev cost", "75-Mile Commute on Public DC Fast Chargers: Membership Math"),
    ("500-miles-per-month-apartment-ev-budget", "500 miles per month ev charging cost apartment", "500 Miles/Month EV Charging Budget for Urban Renters"),
    ("1000-miles-per-month-apartment-ev-budget", "1000 miles per month ev charging cost apartment", "1,000 Miles/Month EV Charging Cost Without a Home Charger"),
    ("1500-miles-per-month-apartment-ev-budget", "1500 miles per month ev charging cost apartment", "1,500 Miles/Month High-Mileage Apartment EV Cost Breakdown"),
    ("2000-miles-per-month-rideshare-apartment-ev-cost", "2000 miles per month rideshare ev charging cost", "2,000 Miles/Month Rideshare EV Charging Cost on Public DCFC"),
    ("apartment-basement-parking-wifi-and-cell-signal-issues", "underground apartment garage ev charger activation", "Underground Apartment Garage Charging: RFID Cards vs. Dead Signal"),
    ("stopping-ev-charger-theft-in-shared-apartments", "preventing ev charger theft shared garage", "Protecting Portable EV Chargers & Adapters in Shared Garages"),
    ("extending-cable-reach-when-ice-cars-block-apartment-stalls", "ev extension cable shared apartment garage", "Dealing With ICEd Apartment Charging Stalls Using Extension Cords"),
    ("moving-apartments-with-an-ev-charging-checklist", "apartment hunting checklist for ev drivers", "Apartment Hunting Checklist for EV Drivers: Panel & Outlet Audit"),
    ("should-you-pay-extra-for-an-ev-ready-apartment-spot", "is paying extra for apartment ev parking spot worth it", "Is Paying $100–$200/Mo Extra for an EV Apartment Spot Worth It?"),
    ("free-public-level-2-chargers-still-worth-it", "are free public level 2 ev chargers worth it", "Using Free Municipal & Retail Level 2 Chargers Strategically"),
    ("weekend-fast-charge-plus-weekday-level-2-blend", "weekend fast charge weekday level 2 blend", "The 70/30 Apartment Blend: Cutting Public EV Spend by 38%"),
    ("overnight-street-charging-winter-snow-guide", "overnight street ev charging winter snow", "Overnight Street EV Charging in Winter: Frozen Ports & Losses"),
]
# Add 90 more apartment guides across US metro apartment types, states, & charging dilemmas to hit 120 cleanly
APT_SUBTOPICS = [
    ("right-to-charge-law", "Right-to-Charge Law for Apartment Renters & Condos", "Explain statutory tenant/condo EV charger approval rules, insurance requirements, and typical installation costs in"),
    ("high-rise-condo-charging", "High-Rise Condo & Tower Garage EV Charging Costs", "Compare HOA submetering, load-sharing pedestals, and public DCFC alternatives for high-rise residents in"),
    ("garden-apartment-charging", "Garden-Style Apartment & Townhome Dryer-Outlet Charging", "Analyze safe 120V/240V dryer-splitter and outdoor carport charging options for low-rise apartments in"),
]
APT_MARKETS = [
    "California", "New York City", "Texas", "Florida", "Illinois & Chicago", "Washington & Seattle",
    "Massachusetts & Boston", "Colorado & Denver", "Oregon & Portland", "New Jersey",
    "Virginia & DC Metro", "Maryland", "Georgia & Atlanta", "Arizona & Phoenix", "Minnesota & Twin Cities",
    "Michigan & Detroit", "Pennsylvania & Philadelphia", "North Carolina & Charlotte", "Tennessee & Nashville", "Nevada & Las Vegas",
    "Utah & Salt Lake City", "Ohio & Columbus", "Wisconsin & Madison", "Connecticut", "Rhode Island",
    "Hawaii", "Missouri & Kansas City", "Indiana & Indianapolis", "South Carolina", "Alabama",
]
for slug, kw, title in APT_TOPICS:
    add_entry(
        slug=slug,
        pillar="apartment-ev-charging-guides",
        is_pillar=False,
        is_transactional=False,
        primary_kw=kw,
        intent="apartment-charging-playbook",
        title=title,
        angle=f"Actionable US apartment renter guide covering {kw} with real $/mile and $/month math.",
        prod_ids=["lectron-level-1-2-portable-j1772-40a", "ev-j1772-extension-cable-20ft", "nacs-charger-lock-ring-2pk"],
    )
for mkt in APT_MARKETS:
    for sfx, title_pfx, angle_pfx in APT_SUBTOPICS:
        ms = slugify(mkt)
        add_entry(
            slug=f"{ms}-{sfx}",
            pillar="apartment-ev-charging-guides",
            is_pillar=False,
            is_transactional=False,
            primary_kw=f"{mkt.lower()} {sfx.replace('-', ' ')} ev",
            intent=f"apartment-{sfx}",
            title=f"{mkt}: {title_pfx}",
            angle=f"{angle_pfx} {mkt}, comparing tenant monthly cost per mile against local public DC fast charging.",
            prod_ids=["lectron-level-1-2-portable-j1772-40a", "ev-charger-lockbox-steel-outdoor", "driveway-sidewalk-cable-ramp-2pk"],
        )

# 5. SILO 5: public-charging-networks-and-memberships (110 articles)
for net in NETWORKS:
    ns = net["slug"]
    nn = net["name"]
    sn = net["shortName"]
    # 4 distinct angles per network = 40 articles
    add_entry(
        slug=f"{ns}-cost-per-kwh-and-fees",
        pillar="public-charging-networks-and-memberships",
        is_pillar=False,
        is_transactional=False,
        primary_kw=f"{nn.lower()} cost per kwh",
        intent="network-rate-card",
        title=f"{nn}: Cost Per kWh, Session & Idle Fees",
        angle=f"Complete fee breakdown for {nn}: standard ${net['standardRateKwh']}/kWh vs member ${net['memberRateKwh']}/kWh, idle fees (${net['idleFeePerMin']}/min), and connector coverage.",
        prod_ids=["lectron-vortex-nacs-to-ccs1", "j1772-to-nacs-lock-combo"],
        network_slug=ns,
    )
    add_entry(
        slug=f"{ns}-off-peak-hours-guide",
        pillar="public-charging-networks-and-memberships",
        is_pillar=False,
        is_transactional=False,
        primary_kw=f"{sn.lower()} off peak charging hours",
        intent="network-off-peak",
        title=f"{sn} Off-Peak Hours & Overnight Discount Strategy",
        angle=f"How apartment drivers time {nn} sessions during off-peak windows ({net['offPeakWindow']}) to slash per-mile fast-charging cost.",
        prod_ids=["a2z-typhoon-pro-nacs-to-ccs1", "tesla-ccs1-to-nacs-adapter"],
        network_slug=ns,
    )
    add_entry(
        slug=f"{ns}-membership-break-even",
        pillar="public-charging-networks-and-memberships",
        is_pillar=False,
        is_transactional=False,
        primary_kw=f"{sn.lower()} membership worth it break even",
        intent="network-membership-breakeven",
        title=f"Is {sn} Membership Worth It? Monthly Break-Even Math",
        angle=f"Exact break-even kWh and monthly charging sessions required to profit from {nn} (${net['monthlyFee']}/mo) across 60 kWh, 75 kWh, and 100 kWh EVs.",
        prod_ids=["lectron-vortex-nacs-to-ccs1", "obdlink-cx-obd2-abrp-scanner"],
        network_slug=ns,
    )
    add_entry(
        slug=f"{ns}-apartment-driver-cost-review",
        pillar="public-charging-networks-and-memberships",
        is_pillar=False,
        is_transactional=False,
        primary_kw=f"using {sn.lower()} as primary apartment charger",
        intent="network-apartment-primary",
        title=f"Relying on {sn} as Your Primary Apartment Charger",
        angle=f"Monthly cost projection, reliability tips, and adapter setup for apartment renters using {nn} as their primary weekly charger.",
        prod_ids=["a2z-typhoon-pro-nacs-to-ccs1", "noco-boost-gb40-jump-starter"],
        network_slug=ns,
    )

# Network comparisons & membership scenarios (70 more articles = 110 total)
NET_COMPS = [
    ("electrify-america-vs-tesla-supercharger-cost", "electrify america vs tesla supercharger cost", "Electrify America vs. Tesla Supercharger: Cost & Membership Math"),
    ("electrify-america-vs-evgo-cost", "electrify america vs evgo cost per kwh", "Electrify America Pass+ vs. EVgo PlusMAX: Which Saves More?"),
    ("tesla-supercharger-vs-evgo-cost", "tesla supercharger vs evgo cost", "Tesla Supercharger Membership vs. EVgo PlusMAX Comparison"),
    ("chargepoint-vs-blink-apartment-l2-cost", "chargepoint vs blink cost per kwh", "ChargePoint vs. Blink: Shared Apartment Level 2 Cost Breakdown"),
    ("chargepoint-vs-electrify-america-cost", "chargepoint vs electrify america cost", "ChargePoint L2 vs. Electrify America DCFC: Cost Per Mile Gap"),
    ("ionna-vs-electrify-america-pricing", "ionna vs electrify america pricing", "IONNA Rechargery vs. Electrify America: 400 kW Rate Comparison"),
    ("rivian-adventure-network-vs-tesla-supercharger", "rivian adventure network vs tesla supercharger cost", "Rivian Adventure Network vs. Tesla Supercharger Pricing for All EVs"),
    ("flo-curbside-vs-chargepoint-cost", "flo vs chargepoint curbside charging cost", "FLO Curbside Street L2 vs. ChargePoint Garage Pricing"),
    ("evgo-pay-as-you-go-vs-evgo-plus-vs-plusmax", "evgo pay as you go vs plus vs plusmax", "EVgo Pay-As-You-Go vs. EVgo Plus vs. PlusMAX Break-Even Chart"),
    ("electrify-america-free-charging-promo-value", "electrify america free charging promo real value", "What 2 Years of Free Electrify America Charging Is Actually Worth"),
]
for slug, kw, title in NET_COMPS:
    add_entry(slug, "public-charging-networks-and-memberships", False, False, kw, "network-comparison", title,
              f"Side-by-side financial comparison of {kw} including per-kWh rates, session fees, idle fees, and monthly break-even thresholds.",
              ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1"])

MILEAGE_TIERS = [300, 500, 750, 1000, 1250, 1500, 2000, 2500]
PACK_TIERS = [
    ("60kwh-compact-ev", "60 kWh Compact EV"),
    ("75kwh-crossover-ev", "75 kWh Crossover EV"),
    ("90kwh-long-range-ev", "90 kWh Long-Range EV"),
    ("120kwh-electric-truck-suv", "120 kWh Electric Truck/SUV"),
]
# 8 * 4 = 32 membership math guides + 28 idle/pricing/app guides = 60 -> total 40+10+60 = 110
for m in MILEAGE_TIERS:
    for ps, pn in PACK_TIERS:
        add_entry(
            slug=f"charging-membership-math-{m}-miles-{ps}",
            pillar="public-charging-networks-and-memberships",
            is_pillar=False,
            is_transactional=False,
            primary_kw=f"ev charging membership worth it at {m} miles {ps.replace('-', ' ')}",
            intent="membership-mileage-pack-matrix",
            title=f"Is a Charging Membership Worth It at {m:,} Mi/Mo ({pn})?",
            angle=f"Exact monthly kWh demand and membership ROI across EA Pass+, Tesla Non-Tesla, and EVgo PlusMAX for a {pn} driving {m:,} miles/month.",
            prod_ids=["lectron-vortex-nacs-to-ccs1", "tesla-ccs1-to-nacs-adapter"],
        )

NET_FEE_GUIDES = [
    ("public-ev-idle-fees-explained", "public ev charger idle fees explained", "Public EV Idle Fees Explained: Tesla, EA & EVgo Grace Periods"),
    ("public-dcfc-congestion-fees-80-percent", "ev fast charger congestion fees above 80 percent", "Supercharger Congestion Fees Above 80% SoC: Real Cost Impact"),
    ("per-kwh-vs-per-minute-ev-charging-billing", "per kwh vs per minute ev charging cost", "Per-kWh vs. Per-Minute Fast Charging Billing: Why Slow EVs Overpay"),
    ("credit-card-tap-vs-network-app-pricing", "credit card reader vs app ev charging price", "Credit Card Tap-to-Pay vs. Network App: Hidden Guest Surcharges"),
    ("plug-and-charge-billing-vs-membership-discounts", "plug and charge billing vs membership discount", "Plug & Charge Convenience vs. App-Activated Membership Discounts"),
    ("how-to-stack-ev-charging-credit-card-rewards", "best credit card rewards for public ev charging", "Cutting Public Charging Costs 3%–5% With EV Category Cashback"),
    ("evgo-autocharge-plus-setup-and-pricing", "evgo autocharge plus pricing", "EVgo Autocharge+ Setup & How It Applies PlusMAX Member Rates"),
    ("tesla-magic-dock-pricing-for-non-teslas", "tesla magic dock supercharger pricing non tesla", "Tesla Magic Dock Pricing vs. Adapter Access for Non-Tesla EVs"),
    ("walmart-ev-charging-network-cost-guide", "walmart ev charging cost per kwh", "Walmart Electrify America & Walmart Charging Cost Benchmarks"),
    ("target-and-meijer-ev-charging-costs", "target meijer ev charging cost", "Target & Regional Grocery Plaza EV Charging Rates & Time Limits"),
    ("whole-foods-and-trader-joes-ev-charging", "whole foods ev charging cost", "Whole Foods & Urban Mall Level 2/DCFC Charging Cost Guide"),
    ("mall-parking-garage-ev-charging-plus-parking-fee", "parking garage fee plus ev charging cost", "The Parking-Fee Trap: When Garage Entry Doubles Your $/kWh"),
    ("airport-long-term-parking-ev-charging-costs", "airport parking ev charging cost", "Airport Parking EV Charging: Free L2 Perks vs. Daily Lot Fees"),
    ("hotel-ev-charging-fees-for-road-trips", "hotel ev charging cost road trips", "Hotel Destination Charging Costs: Free L2 vs. Valet Flat Fees"),
    ("national-park-and-rural-corridor-ev-charging-rates", "rural corridor fast charging cost", "Rural Corridor Fast Charging Rates: Why Remote Stalls Cost More"),
    ("nevi-funded-corridor-chargers-pricing-rules", "nevi funded ev charger pricing", "NEVI-Funded Highway Fast Chargers: Pricing Transparency Rules"),
    ("2026-public-charging-session-fees-compared", "ev charging session fees compared", "Session Initiation Fees Compared: Which Networks Charge $0.99+?"),
    ("how-to-avoid-pre-authorization-holds-on-ev-apps", "ev charging app authorization holds", "Avoiding $40–$50 Pre-Authorization Holds Across EV Charging Apps"),
    ("sharing-one-charging-membership-across-two-evs", "sharing ev charging membership two cars", "Can a Two-EV Apartment Household Share One Fast-Charge Plan?"),
    ("canceling-ev-charging-memberships-seasonally", "pausing ev charging membership seasonally", "Month-to-Month Membership Strategy: Subscribing Only for Road Trips"),
    ("blended-l2-and-ea-pass-plus-monthly-budget", "blended level 2 and pass plus monthly cost", "Combining Free/Cheap L2 With EA Pass+ for Optimal Monthly Spend"),
    ("cost-of-charging-80-to-100-percent-on-dcfc", "cost of charging 80 to 100 percent fast charger", "Why the 80%–100% Taper Kills Fast-Charging Economics on Per-Min Stalls"),
    ("350kw-vs-150kw-vs-50kw-charger-cost-difference", "350kw vs 150kw vs 50kw charger price", "350 kW vs. 150 kW vs. 50 kW Dispensers: Does Speed Change Cost?"),
    ("roaming-fees-between-chargepoint-evgo-and-flo", "ev charging network roaming fees", "Network Roaming Surcharges: Why Native Apps Beat Cross-Network Tap"),
    ("ev-charging-membership-break-even-at-20-cents-kwh", "ev membership savings at 14 cents discount", "Sensitivity Table: Membership Break-Even from $0.08 to $0.20/kWh Off"),
    ("non-tesla-supercharger-peak-vs-off-peak-rates", "non tesla supercharger peak vs off peak cost", "Non-Tesla Supercharger Peak vs. Off-Peak Rates Across Top Metros"),
    ("public-chademo-charging-costs-and-availability", "chademo fast charging cost nissan leaf", "CHAdeMO Fast Charging Costs for Nissan Leaf Apartment Drivers"),
    ("workplace-chargepoint-waitlist-and-cost-management", "workplace chargepoint pricing waitlist", "Managing Workplace ChargePoint Waitlists & 4-Hour Idle Penalties"),
]
for slug, kw, title in NET_FEE_GUIDES:
    add_entry(slug, "public-charging-networks-and-memberships", False, False, kw, "network-fee-analysis", title,
              f"Quantitative US public charging guide detailing {kw} for cost-conscious apartment EV drivers.",
              ["lectron-vortex-nacs-to-ccs1", "j1772-to-nacs-lock-combo"])

# 6. SILO 6: home-vs-public-charging-comparisons (105 articles)
RATES = [10, 12, 15, 18, 22, 26, 30, 35, 42, 48, 55, 62]
MILES_LIST = [600, 1000, 1500]
# 12 * 3 = 36 rate x mileage comparisons
for r in RATES:
    for m in MILES_LIST:
        add_entry(
            slug=f"ev-charging-cost-at-{r}-cents-kwh-{m}-miles",
            pillar="home-vs-public-charging-comparisons",
            is_pillar=False,
            is_transactional=False,
            primary_kw=f"ev charging cost at {r} cents per kwh {m} miles",
            intent="rate-mileage-comparison",
            title=f"EV Cost at $0.{r:02d}/kWh & {m:,} Mi/Mo vs. Gas & Hybrid",
            angle=f"Exact cost per mile and monthly energy bill at $0.{r:02d}/kWh across {m:,} miles/month for compact EVs, crossovers, and trucks vs. 28 MPG gas and 48 MPG hybrid cars.",
            prod_ids=["chargepoint-home-flex-nema-14-50", "lectron-level-1-2-portable-j1772-40a"],
        )

# 69 more comparisons (gas prices, L1 vs L2 vs DCFC, 3-yr/5-yr TCO, MPG equivalents) = 105 total
GAS_PRICES = ["2-75", "3-00", "3-25", "3-50", "3-75", "4-00", "4-50", "5-00", "5-50"]
for gp in GAS_PRICES:
    gp_dot = gp.replace("-", ".")
    add_entry(
        slug=f"ev-vs-gas-at-{gp}-per-gallon",
        pillar="home-vs-public-charging-comparisons",
        is_pillar=False,
        is_transactional=False,
        primary_kw=f"ev vs gas cost at ${gp_dot} per gallon",
        intent="gas-price-breakeven",
        title=f"EV Charging vs. ${gp_dot}/Gallon Gas: Exact $/kWh Break-Even",
        angle=f"At ${gp_dot}/gal gasoline, calculate the exact $/kWh threshold where home L2, apartment L2, and public DC fast charging beat 25, 30, and 45 MPG cars.",
        prod_ids=["emporia-level-2-ev-charger-48a", "lectron-level-1-2-portable-j1772-40a"],
    )

COMP_EXTRA = [
    ("level-1-vs-level-2-charging-cost-difference", "level 1 vs level 2 charging cost difference", "Level 1 (120V) vs. Level 2 (240V): Why L1 Wastes ~4% More Electricity"),
    ("home-charging-vs-public-fast-charging-annual-cost", "home charging vs public fast charging annual cost", "Home Charging vs. 100% Public Fast Charging: 1-Year Dollar Gap"),
    ("ev-vs-50-mpg-hybrid-prius-corolla-energy-cost", "ev on public charging vs 50 mpg hybrid cost", "EV on Public Fast Chargers vs. 50 MPG Hybrid: Which Wins Per Mile?"),
    ("ev-vs-28-mpg-gas-suv-annual-fuel-savings", "ev vs 28 mpg gas suv fuel savings", "EV vs. 28 MPG Compact Gas SUV: Home vs. Apartment Energy Savings"),
    ("ev-vs-18-mpg-pickup-truck-energy-cost", "electric truck vs gas truck cost per mile", "Electric Pickup (2.2 mi/kWh) vs. 18 MPG Gas Truck: Fuel Cost Math"),
    ("3-year-apartment-ev-charging-cost-vs-homeowner", "3 year apartment ev charging cost vs home", "3-Year Apartment Public Charging Spend vs. Homeowner L2 Cost"),
    ("5-year-ev-energy-savings-home-vs-public", "5 year ev energy savings home vs public", "5-Year EV Energy Cost: $0.13/kWh Home vs. $0.48/kWh Public DCFC"),
    ("time-of-use-overnight-vs-peak-residential-rates", "tou overnight vs peak residential ev charging cost", "Time-of-Use Midnight Charging vs. Peak Utility Tier Savings"),
    ("free-nights-texas-electric-plan-ev-math", "texas free nights electric plan ev charging math", "Are 'Free Nights' Texas Electricity Plans Actually Cheaper for EVs?"),
    ("solar-excess-ev-charging-vs-grid-tou", "solar ev charging vs off peak grid cost", "Surplus Rooftop Solar EV Charging vs. Off-Peak Grid Opportunity Cost"),
    ("workplace-free-l2-plus-weekend-dcfc-vs-home", "workplace l2 plus weekend dcfc vs home charging", "Free Workplace L2 + Weekend DCFC vs. Home Garage Level 2"),
    ("cost-of-0-to-100-percent-charge-by-battery-size", "cost to fully charge 60 75 100 kwh ev", "Cost to Charge 60 kWh, 75 kWh & 100 kWh EVs From 0% to 100%"),
    ("cost-to-add-100-miles-of-range-home-vs-public", "cost to add 100 miles ev range", "Cost to Add 100 Miles of EV Range: Home L2 vs. Apartment L2 vs. DCFC"),
    ("cost-to-add-200-miles-of-range-highway-vs-home", "cost to add 200 miles ev range", "Cost to Add 200 Miles of Range: Highway Supercharger vs. Home"),
    ("paying-for-apartment-l2-install-vs-public-charging", "cost of installing apartment ev outlet vs public", "Payback Period: Splitting a $900 Landlord L2 Outlet vs. Public DCFC"),
    ("submetered-apartment-garage-vs-public-fast-charger", "apartment garage charging vs public fast charger", "Apartment $0.30/kWh Garage L2 vs. $0.42/kWh Off-Peak DCFC"),
    ("ev-charger-installation-payback-for-renters", "portable ev charger payback period renters", "Payback Math on a $299 Portable L2 Charger for Duplex Renters"),
    ("high-electricity-states-ev-vs-gas-cost", "high electricity states ev vs gas cost", "High-Rate States (CA, MA, CT, HI): When EVs Still Beat Gas"),
    ("low-electricity-states-ev-vs-gas-cost", "low electricity states ev vs gas cost", "Low-Rate States (WA, ID, TN, LA, UT): Sub-3.5¢/Mile EV Benchmarks"),
    ("50-percent-home-50-percent-public-charging-budget", "50 home 50 public charging monthly budget", "50% Home / 50% Road-Trip Public Charging Annual Cost Model"),
    ("100-percent-supercharger-cost-vs-gas", "100 percent tesla supercharger cost vs gas", "Living 100% on Tesla Superchargers: Cost Per Mile vs. Gasoline"),
    ("100-percent-electrify-america-cost-vs-gas", "100 percent electrify america cost vs gas", "Living 100% on Electrify America Pass+ vs. a 32 MPG Sedan"),
    ("100-percent-public-level-2-cost-vs-gas", "100 percent public level 2 charging cost", "Relying 100% on Public Level 2 Stations: Real Monthly Spend"),
    ("cost-per-mile-sedan-ev-vs-3-row-ev-suv", "sedan ev vs 3 row suv ev charging cost", "4.1 mi/kWh EV Sedan vs. 2.5 mi/kWh 3-Row SUV: Annual kWh Gap"),
    ("used-chevy-bolt-apartment-charging-budget", "used chevy bolt apartment public charging cost", "Used Chevy Bolt EV on Public Chargers: Slow 55 kW DCFC Cost Guide"),
    ("used-nissan-leaf-apartment-charging-budget", "used nissan leaf apartment charging cost", "Used Nissan Leaf Apartment Budget: L2 Reliance vs. CHAdeMO"),
    ("used-tesla-model-3-apartment-charging-cost", "used tesla model 3 apartment charging cost", "Used Tesla Model 3 Apartment Cost: Supercharger Off-Peak Math"),
    ("two-ev-household-charging-cost-comparison", "two ev household monthly electric bill", "Two-EV Household Charging Cost: Staggered L2 vs. Public Mix"),
    ("flat-rate-utility-vs-ev-tou-rider-comparison", "flat utility rate vs ev tou rider savings", "Flat Residential Rate vs. Dedicated EV Time-of-Use Utility Rider"),
    ("winter-ev-vs-winter-hybrid-cost-per-mile", "winter ev vs winter hybrid cost per mile", "Winter Cost Showdown: 20°F Public-Charged EV vs. 42 MPG Hybrid"),
    ("summer-heat-ev-vs-gas-cost-per-mile", "summer ac ev vs gas cost per mile", "100°F Summer Traffic: EV A/C Efficiency vs. Idling Gas Cars"),
    ("rideshare-uber-lyft-ev-charging-profit-math", "uber lyft ev charging cost per mile", "Uber & Lyft EV Drivers: Protecting Margin Under $0.45/kWh Public DCFC"),
    ("weekend-road-trip-500-miles-ev-vs-gas-cost", "500 mile weekend road trip ev vs gas cost", "500-Mile Weekend Road Trip: Public DCFC Cost vs. 30 MPG Gas"),
    ("cross-country-2500-mile-ev-vs-gas-cost", "cross country road trip ev vs gas cost", "2,500-Mile Cross-Country EV Trip Cost vs. Gasoline & Hotel L2"),
    ("overnight-hotel-free-l2-savings-on-trips", "free hotel ev charging road trip savings", "How 1 Night of Free Hotel L2 Cuts Road-Trip Charging Spend 35%"),
    ("grocery-dc-fast-vs-overnight-ac-cost", "20 minute fast charge vs overnight ac cost", "20-Minute Grocery Fast Charge vs. Overnight 120V/240V AC Math"),
    ("ev-monthly-payment-plus-charging-vs-gas-car", "ev monthly fuel savings vs car payment", "Realistic Monthly Fuel Savings: Home $130/Mo Saved vs. Public $45/Mo"),
    ("commercial-fleet-van-charging-cost-per-mile", "electric delivery van cost per mile", "Light Commercial Electric Van Cost Per Mile: Depot L2 vs. Public DCFC"),
    ("motorcycle-and-phev-level-1-apartment-cost", "level 1 120v charging cost at 12 amps", "12-Amp 120V Outlet Monthly Cost: Exact kWh Draw Over 10 Hours/Night"),
    ("how-electricity-taxes-and-delivery-fees-raise-kwh-cost", "utility delivery fees true kwh rate calculation", "Reading Your Electric Bill: Why 'Supply Rate' Hides True $/kWh Cost"),
    ("tiered-utility-rate-trap-for-home-ev-charging", "tiered utility rate ev charging cost", "The Tiered Utility Rate Trap: Pushing Your Whole Apartment Bill Higher"),
    ("prepaying-utility-off-peak-credit-vs-public-pass", "utility ev bill credit vs public charging pass", "Utility Monthly EV Credits ($5–$15/Mo) vs. Public Network Passes"),
    ("renting-an-ev-for-a-week-charging-cost-guide", "rental ev charging cost vs gas", "Renting an EV for 1 Week: Public Fast-Charging Cost vs. Rental Gas"),
    ("comparing-cost-per-mile-at-65-vs-75-mph", "ev cost per mile at 65 mph vs 75 mph", "Why Driving 75 mph Instead of 65 mph Costs 22% More Per Mile in an EV"),
    ("when-public-charging-costs-more-than-gasoline", "when ev public charging costs more than gas", "The Red Line: When Public DCFC Costs More Per Mile Than Gasoline"),
    ("how-to-keep-public-ev-charging-under-10-cents-mile", "how to keep public ev charging under 10 cents per mile", "Blueprint: Keeping 100% Public Apartment EV Charging Under $0.10/Mile"),
    ("cost-of-preconditioning-battery-plugged-in-vs-unplugged", "ev battery preconditioning cost plugged in", "Grid Preconditioning vs. Street-Parked Cold-Soak Energy Penalty"),
    ("ev-charging-cost-for-college-students-on-campus", "college campus ev charging cost", "College Campus EV Charging Costs: Student Lot L2 vs. Town DCFC"),
    ("nurse-and-shift-worker-daytime-off-peak-ev-charging", "shift worker daytime off peak ev charging", "Shift-Worker Advantage: Hitting 9 AM–3 PM Solar/Off-Peak DCFC Rates"),
    ("retiree-low-mileage-300-mi-month-ev-cost", "low mileage ev charging cost 300 miles month", "300 Miles/Month Driver: Level 1 Outlet vs. Paying for Fast-Charge Passes"),
    ("multi-unit-condo-submeter-cost-per-kwh-benchmark", "condo submeter ev charging rate benchmark", "Condo HOA EV Submeter Rates: Fair Utility Pass-Through vs. Markup"),
    ("city-parking-meter-plus-ev-charging-combined-cost", "curbside meter plus ev charging cost", "Metered Street Parking + Level 2 Charging: Combined Hourly Cost"),
    ("public-l2-free-first-2-hours-then-penalty-rate", "public l2 free 2 hours then penalty rate", "How 'Free First 2 Hours' Retail Chargers Spike to $5/Hr After Hour 2"),
    ("charging-twice-a-week-vs-daily-topping-off-cost", "charging twice a week vs daily top off cost", "Does Charging Twice a Week Cost Less Than Daily Top-Offs?"),
    ("ev-towing-a-trailer-cost-per-mile-doubling", "ev towing cost per mile increase", "Towing With an Electric SUV/Truck: Why Cost Per Mile Doubles"),
    ("mountain-elevation-climbing-ev-kwh-cost", "mountain driving ev cost per mile", "Mountain Highway Grades: Net Cost Per Mile After Regen Descent"),
    ("stop-and-go-city-traffic-vs-highway-ev-cost", "city traffic vs highway ev cost per mile", "Why Stop-and-Go City Traffic Makes EVs 25% Cheaper Per Mile Than Highway"),
    ("heated-seats-vs-cabin-heater-kwh-cost", "heated seats vs cabin heater ev range cost", "Heated Seats (60W) vs. Resistive Cabin Heater (5,000W) Cost Math"),
    ("heat-pump-ev-vs-resistive-heater-winter-cost", "heat pump vs resistive heater ev winter cost", "Heat Pump EVs vs. Older Resistive Heaters: Winter $/Mile Gap"),
    ("all-season-vs-ev-low-rolling-resistance-tires-kwh", "ev tires vs regular tires mi per kwh cost", "Replacement Tires Without Low Rolling Resistance: Hidden 8% $/Mi Tax"),
]
for slug, kw, title in COMP_EXTRA:
    add_entry(slug, "home-vs-public-charging-comparisons", False, False, kw, "charging-cost-comparison", title,
              f"Data-driven US EV energy comparison analyzing {kw} with realistic efficiency losses and utility pricing.",
              ["chargepoint-home-flex-nema-14-50", "lectron-level-1-2-portable-j1772-40a"])

# 7. SILO 7: ev-charging-efficiency-and-kwh-math (95 articles)
EFF_TOPICS = [
    ("how-to-calculate-ev-cost-per-mile-step-by-step", "how to calculate ev cost per mile", "How to Calculate EV Cost Per Mile (Including Charging Losses)"),
    ("wall-to-wheel-ev-charging-efficiency-losses", "ev charging efficiency losses 120v 240v dcfc", "Wall-to-Wheel Charging Losses: 120V (15%) vs. 240V (11%) vs. DCFC (6%)"),
    ("converting-mi-per-kwh-to-kwh-per-100-miles", "convert mi per kwh to kwh per 100 miles", "EV Efficiency Math: Converting mi/kWh, kWh/100 mi, Wh/mi & MPGe"),
    ("mpge-explained-why-it-hides-charging-cost", "mpge explained vs cost per mile", "Why EPA MPGe Hides Your Real Charging Bill (And What to Track Instead)"),
    ("sentry-mode-vampire-drain-monthly-cost", "tesla sentry mode vampire drain monthly cost", "Sentry Mode Vampire Drain Cost for Street-Parked Apartment Teslas"),
    ("cabin-overheat-protection-monthly-kwh-cost", "cabin overheat protection kwh cost per month", "Cabin Overheat Protection & App Wake-Up Drain: Monthly kWh Audit"),
    ("cold-weather-ev-efficiency-loss-by-temperature", "cold weather ev range loss by temperature", "Cold Weather EV Consumption Curve: 50°F, 32°F, 15°F & 0°F Costs"),
    ("cold-battery-dc-fast-charging-speed-and-cost", "cold battery fast charging derating cost", "Why Unpreconditioned Cold Batteries Take 2x Longer at Public DCFC"),
    ("hot-summer-ac-and-battery-cooling-kwh-cost", "summer ac ev battery cooling kwh cost", "95°F+ Summer Driving: Cabin A/C & Battery Thermal Load in kWh/Mi"),
    ("highway-speed-55-65-70-75-80-mph-efficiency-chart", "ev efficiency at 65 70 75 80 mph", "Aerodynamic Drag Math: EV Cost Per Mile at 55, 65, 70, 75 & 80 mph"),
    ("tire-pressure-psi-impact-on-ev-mi-per-kwh", "low tire pressure ev range loss cost", "How 5 PSI Underinflation Cuts EV Range & Increases Monthly Spend"),
    ("roof-rack-and-cargo-box-ev-efficiency-loss", "roof box cargo rack ev range loss", "Roof Boxes & Bike Racks: The Real 15%–25% Highway kWh Penalty"),
    ("18-inch-aero-wheels-vs-21-inch-performance-wheels", "18 inch vs 21 inch wheels ev efficiency cost", "18-Inch Aero Wheels vs. 20–21-Inch Wheels: Annual kWh Cost Gap"),
    ("regenerative-braking-one-pedal-efficiency-savings", "regenerative braking how much kwh saved", "Regenerative Braking Efficiency: Real Energy Recovery in City Driving"),
    ("gross-vs-usable-battery-kwh-explained", "gross vs usable ev battery capacity", "Gross vs. Usable kWh Battery Capacity: Why a 77 kWh Pack Bills 82 kWh"),
    ("battery-degradation-after-50k-and-100k-miles", "ev battery degradation effect on charging cost", "Does 8% Battery Degradation Increase Your Cost Per Mile?"),
    ("lfp-vs-nmc-battery-charging-efficiency-and-cold", "lfp vs nmc battery winter charging efficiency", "LFP vs. NMC EV Batteries: 100% Daily Charging & Winter Efficiency"),
    ("800-volt-vs-400-volt-dc-fast-charging-losses", "800v vs 400v ev charging efficiency", "800V Architecture (Ioniq 5/EV6/Porsche) vs. 400V DCFC Losses"),
    ("why-dashboard-mi-per-kwh-undercounts-electric-bill", "ev dashboard efficiency vs utility meter bill", "Dashboard mi/kWh vs. Utility Meter: Accounting for Wall Losses"),
    ("measuring-exact-120v-wall-draw-with-kwh-meter", "measuring 120v ev charging kwh with meter", "Auditing 120V Apartment Charging With an Inline kWh Power Meter"),
    ("12v-battery-maintenance-drain-in-ev-and-phev", "ev 12v auxiliary battery drain charging", "How EV 12V Auxiliary Battery Top-Ups Consume High-Voltage Pack kWh"),
    ("rain-and-wet-pavement-rolling-resistance-ev", "rain wet roads ev efficiency loss", "Heavy Rain & Standing Water: Why Wet Pavement Cuts EV mi/kWh 10%"),
    ("headwind-vs-tailwind-highway-ev-consumption", "headwind vs tailwind ev range impact", "20 mph Headwinds on Interstate Trips: Adjusting Expected $/Mile"),
    ("preconditioning-en-route-to-supercharger-kwh-cost", "en route battery preconditioning kwh usage", "Is En-Route Battery Heating Worth the Extra 2–4 kWh Before DCFC?"),
    ("charging-from-10-to-80-vs-50-to-80-efficiency", "charging 10 to 80 vs 50 to 80 efficiency", "Optimal Arrival State-of-Charge: Why 10%–65% Captures Peak DC Speeds"),
]
# Add 70 specific efficiency math & vehicle/scenario kWh conversion guides to reach 95 cleanly
for i in range(1, 36):
    kwh100 = 20 + i  # 21 to 55 kWh/100mi
    mpk = round(100.0 / kwh100, 2)
    add_entry(
        slug=f"{kwh100}-kwh-per-100-miles-cost-guide",
        pillar="ev-charging-efficiency-and-kwh-math",
        is_pillar=False,
        is_transactional=False,
        primary_kw=f"{kwh100} kwh per 100 miles cost",
        intent="kwh-100mi-benchmark",
        title=f"{kwh100} kWh/100 Mi ({mpk} mi/kWh) Real Cost Per Mile Chart",
        angle=f"Full cost-per-mile conversion table for an EV averaging {kwh100} kWh/100 mi ({mpk} mi/kWh) across $0.10–$0.60/kWh rates and L1/L2/DCFC losses.",
        prod_ids=["obdlink-cx-obd2-abrp-scanner", "fanttik-x8-apex-tire-inflator"],
    )
for j in range(1, 36):
    # 35 specific kWh/efficiency scenarios (battery sizes 40..140 kWh, amp levels, weather, AC vs DC heat)
    pct_val = 20 + j * 2
    if j <= 15:
        pack = 45 + j * 5  # 50..120 kWh
        add_entry(
            slug=f"how-many-kwh-to-charge-{pack}-kwh-ev-20-to-80",
            pillar="ev-charging-efficiency-and-kwh-math",
            is_pillar=False,
            is_transactional=False,
            primary_kw=f"how many kwh to charge {pack} kwh ev 20 to 80",
            intent="pack-20-80-kwh-math",
            title=f"{pack} kWh EV Battery: Exact Wall kWh & Cost for 20%–80%",
            angle=f"Calculate net battery kWh ({round(pack*0.6,1)} kWh) vs. gross wall-billed kWh on L2 (11% loss) and DCFC (6% loss) for a {pack} kWh EV.",
            prod_ids=["obdlink-cx-obd2-abrp-scanner", "kill-a-watt-120v-ev-meter"],
        )
    else:
        mi = (j - 15) * 25  # 25..500 miles
        add_entry(
            slug=f"how-many-kwh-for-{mi}-miles-in-an-ev",
            pillar="ev-charging-efficiency-and-kwh-math",
            is_pillar=False,
            is_transactional=False,
            primary_kw=f"how many kwh for {mi} miles in an ev",
            intent="miles-to-kwh-conversion",
            title=f"How Many kWh Does {mi} Miles of EV Driving Actually Use?",
            angle=f"Wall-billed kWh and dollar cost for a {mi}-mile trip across 2.4, 3.3, and 4.1 mi/kWh EVs in mild vs. winter weather.",
            prod_ids=["obdlink-cx-obd2-abrp-scanner", "fanttik-x8-apex-tire-inflator"],
        )

for slug, kw, title in EFF_TOPICS:
    add_entry(slug, "ev-charging-efficiency-and-kwh-math", False, False, kw, "efficiency-math", title,
              f"Engineering and cost math guide explaining {kw} for US EV and PHEV owners.",
              ["obdlink-cx-obd2-abrp-scanner", "fanttik-x8-apex-tire-inflator"])

# 8. SILO 8: ev-connector-standards-and-compatibility (90 articles)
CONN_TOPICS = [
    ("nacs-vs-ccs1-vs-j1772-explained", "nacs vs ccs1 vs j1772 explained", "NACS (SAE J3400) vs. CCS1 vs. J1772: US Connector Guide"),
    ("ul-2252-safety-standard-for-ev-adapters", "ul 2252 standard for nacs ccs1 adapters", "What UL 2252 Certification Means for NACS-to-CCS1 Adapters"),
    ("80-percent-nec-continuous-load-rule-ev-charging", "80 percent nec continuous load rule ev charging", "The 80% NEC Continuous Load Rule: Safe Amps on 15A–50A Outlets"),
    ("nema-5-15-outlet-ev-charging-amps-and-speed", "nema 5-15 ev charging amps speed", "NEMA 5-15 (120V 15A) Standard Outlet: Safe 12A EV Charging Math"),
    ("nema-5-20-outlet-ev-charging-speed", "nema 5-20 ev charging speed 16a", "NEMA 5-20 (120V 20A) T-Slot Outlet: 33% Faster Apartment Level 1"),
    ("nema-6-20-outlet-ev-charging-speed", "nema 6-20 ev charging 240v 16a", "NEMA 6-20 (240V 20A) Outlet: Converting Workshop Plugs to 3.8 kW L2"),
    ("nema-14-30-dryer-outlet-ev-charging-guide", "nema 14-30 dryer outlet ev charging", "NEMA 14-30 (4-Prong Dryer) EV Charging: Strict 24A Safety Rules"),
    ("nema-10-30-legacy-dryer-outlet-ev-guide", "nema 10-30 3 prong dryer ev charging", "NEMA 10-30 (3-Prong Legacy Dryer) Charging Safety for Older Rentals"),
    ("nema-14-50-ev-outlet-standard-guide", "nema 14-50 ev outlet industrial vs residential", "NEMA 14-50 EV Charging: Why Cheap Dryer Receptacles Melt at 40A"),
    ("nema-tt-30-rv-outlet-ev-wiring-warning", "nema tt-30 rv outlet ev charging wiring", "NEMA TT-30 RV Pedestal Warning: Why RV Adapters Fail on EVs"),
    ("can-you-use-tesla-destination-charger-on-non-tesla", "can non tesla use tesla destination charger", "Using Tesla Wall Connectors & Destination Chargers With Non-Tesla EVs"),
    ("can-you-use-nacs-to-ccs1-adapter-on-ac-station", "can nacs to ccs1 adapter work on ac level 2", "Why DC NACS-to-CCS1 Adapters Will NOT Work on AC Destination Chargers"),
    ("can-tesla-drivers-use-electrify-america-ccs1", "can tesla use electrify america ccs1 adapter", "How Tesla Drivers Use Electrify America & EVgo via CCS1 Adapters"),
    ("v2-vs-v3-vs-v4-tesla-supercharger-compatibility", "tesla v2 vs v3 vs v4 supercharger compatibility", "V2 vs. V3 vs. V4 Superchargers: Which Ones Accept Non-Tesla EVs?"),
    ("plug-and-charge-iso-15118-explained", "plug and charge iso 15118 explained", "Plug & Charge (ISO 15118): Setup, Networks & App Rate Caveats"),
    ("ac-onboard-charger-limits-7kw-11kw-19kw", "ev onboard ac charger 7.2 kw vs 11.5 kw vs 19.2 kw", "Onboard AC Charger Limits: 7.2 kW vs. 11.5 kW vs. 19.2 kW Explained"),
    ("208v-commercial-apartment-l2-voltage-drop", "208v vs 240v apartment ev charging speed", "Why Commercial 208V Apartment Chargers Run 13% Slower Than 240V"),
    ("extension-cord-awg-gauge-rules-for-ev-charging", "extension cord awg gauge for ev charging", "10 AWG vs. 12 AWG vs. 14 AWG: Safe Extension Cord Sizing for 120V EVs"),
    ("j1772-extension-cable-vs-nema-extension-cord", "j1772 extension cable vs nema 14-50 extension", "J1772 Extension Cable vs. NEMA 14-50 Extension: Which Is Safer?"),
    ("gfci-breaker-tripping-with-portable-ev-chargers", "gfci breaker tripping ev charger fix", "Why NEMA 14-50 GFCI Breakers Nuisance-Trip With Portable EVSEs"),
]
for slug, kw, title in CONN_TOPICS:
    add_entry(slug, "ev-connector-standards-and-compatibility", False, False, kw, "connector-standard-tech", title,
              f"Technical EV charging standard and outlet compatibility guide covering {kw}.",
              ["lectron-vortex-nacs-to-ccs1", "lectron-tesla-to-j1772-48a"])

# Add 70 automaker & vehicle-specific Supercharger / connector compatibility guides -> 90 total
COMPAT_VEHICLES = (UNIQ_BEVS + UNIQ_PHEVS)[:70]
for v in COMPAT_VEHICLES:
    if v["powertrain"] == "BEV":
        add_entry(
            slug=f"{v['slug']}-supercharger-and-charger-compatibility",
            pillar="ev-connector-standards-and-compatibility",
            is_pillar=False,
            is_transactional=False,
            primary_kw=f"{v['name'].lower()} tesla supercharger and nacs compatibility",
            intent="vehicle-connector-compat",
            title=f"{v['name']} Charging Port, Supercharger & Adapter Guide",
            angle=f"Exact connector specs ({v['nativePort']}, {v['maxAcKw']} kW AC, {v['maxDcKw']} kW DC) and Tesla Supercharger access status ({v['superchargerAccess']}) for the {v['name']}.",
            prod_ids=v["compatibleProductIds"],
            vehicle_slug=v["slug"],
        )
    else:
        add_entry(
            slug=f"{v['slug']}-charger-port-and-outlet-compatibility",
            pillar="ev-connector-standards-and-compatibility",
            is_pillar=False,
            is_transactional=False,
            primary_kw=f"{v['name'].lower()} charger port and supercharger compatibility",
            intent="phev-connector-compat",
            title=f"{v['name']} J1772 Port, AC Speed & Destination Charger Guide",
            angle=f"Explain why the {v['name']} uses {v['nativePort']} ({v['maxAcKw']} kW AC), cannot use DC Superchargers, and how it connects to Tesla Destination L2.",
            prod_ids=v["compatibleProductIds"],
            vehicle_slug=v["slug"],
        )

# 9. SILO 9: ev-charging-rebates-and-incentives (90 articles)
ALL_STATES = [
    ("Alabama", "AL", 203), ("Alaska", "AK", 100), ("Arizona", "AZ", 0), ("Arkansas", "AR", 200),
    ("California", "CA", 118), ("Colorado", "CO", 55), ("Connecticut", "CT", 0), ("Delaware", "DE", 0),
    ("Florida", "FL", 0), ("Georgia", "GA", 223), ("Hawaii", "HI", 50), ("Idaho", "ID", 140),
    ("Illinois", "IL", 100), ("Indiana", "IN", 221), ("Iowa", "IA", 130), ("Kansas", "KS", 100),
    ("Kentucky", "KY", 120), ("Louisiana", "LA", 110), ("Maine", "ME", 0), ("Maryland", "MD", 125),
    ("Massachusetts", "MA", 0), ("Michigan", "MI", 140), ("Minnesota", "MN", 75), ("Mississippi", "MS", 150),
    ("Missouri", "MO", 105), ("Montana", "MT", 130), ("Nebraska", "NE", 75), ("Nevada", "NV", 0),
    ("New Hampshire", "NH", 100), ("New Jersey", "NJ", 250), ("New Mexico", "NM", 0), ("New York", "NY", 0),
    ("North Carolina", "NC", 214), ("North Dakota", "ND", 120), ("Ohio", "OH", 200), ("Oklahoma", "OK", 110),
    ("Oregon", "OR", 154), ("Pennsylvania", "PA", 200), ("Rhode Island", "RI", 0), ("South Carolina", "SC", 120),
    ("South Dakota", "SD", 50), ("Tennessee", "TN", 200), ("Texas", "TX", 200), ("Utah", "UT", 138),
    ("Vermont", "VT", 89), ("Virginia", "VA", 128), ("Washington", "WA", 225), ("West Virginia", "WV", 200),
    ("Wisconsin", "WI", 175), ("Wyoming", "WY", 200),
]
for st_name, st_code, ev_fee in ALL_STATES:
    st_slug = slugify(st_name)
    add_entry(
        slug=f"{st_slug}-ev-registration-fee-and-charging-rebates",
        pillar="ev-charging-rebates-and-incentives",
        is_pillar=False,
        is_transactional=False,
        primary_kw=f"{st_name.lower()} ev registration fee and charging rebates",
        intent="state-ev-fee-and-rebates",
        title=f"{st_name} EV Registration Fee (${ev_fee}/Yr) & Charging Rebates",
        angle=f"Analyze {st_name}'s ${ev_fee}/year EV road-use registration fee in cents per mile alongside local utility TOU credits and multifamily charger incentives.",
        prod_ids=["chargepoint-home-flex-nema-14-50", "emporia-level-2-ev-charger-48a"],
    )

REBATE_EXTRA = [
    ("federal-30c-ev-charger-tax-credit-explained", "federal 30c ev charger tax credit census tract", "Federal 30C EV Charger Tax Credit (30% Up to $1,000): Eligibility Map"),
    ("can-apartment-renters-claim-30c-ev-charger-credit", "can renters claim 30c ev charger tax credit", "Can Apartment Renters or Condos Claim the 30C Charger Credit?"),
    ("multifamily-make-ready-utility-grants-for-landlords", "multifamily ev charger make ready utility grants", "Utility Make-Ready Grants That Pay Landlords to Install Apartment L2"),
    ("pge-pre-owned-ev-charging-credit-california", "pge ev charging rebate california", "PG&E Residential & Multifamily EV Charging Credits in California"),
    ("sce-charge-ready-apartment-program", "sce charge ready home apartment rebate", "Southern California Edison (SCE) Charge Ready Apartment Rebates"),
    ("con-edison-smartcharge-ny-rewards", "con edison smartcharge new york rewards", "Con Edison SmartCharge NY: Earning Monthly Off-Peak Cash Rewards"),
    ("comed-hourly-pricing-and-l2-rebate-illinois", "comed ev charger rebate illinois", "ComEd Illinois Up-to-$3,750 Charger Rebate & Hourly Pricing Math"),
    ("xcel-energy-ev-accelerate-at-home-colorado-mn", "xcel energy ev charger rebate program", "Xcel Energy EV Charger Programs in Colorado & Minnesota"),
    ("duke-energy-charger-prep-credit-programs", "duke energy ev charger prep credit", "Duke Energy Charger Prep Credits Across NC, SC, FL & Midwest"),
    ("fpl-evolution-home-program-florida", "fpl evolution home ev charging florida", "FPL Evolution Home Flat-Rate Unlimited Off-Peak Program Math"),
    ("pse-and-seattle-city-light-multifamily-rebates", "seattle ev charger multifamily rebates", "Seattle City Light & PSE Apartment EV Charging Rebates"),
    ("eversource-managed-charging-new-england", "eversource ev charger rebate managed charging", "Eversource Make-Ready & Off-Peak Managed Charging in MA & CT"),
    ("georgia-power-ev-charger-rebate-and-tou", "georgia power ev charger rebate", "Georgia Power $200–$250 EV Charger Rebate & Super Off-Peak Plan"),
    ("dte-energy-michigan-ev-charger-rebate", "dte energy ev charger rebate michigan", "DTE Energy $500 Off-Peak EV Charger Rebate & Nighttime Rate"),
    ("consumers-energy-powermidrive-rebate", "consumers energy ev charger rebate", "Consumers Energy PowerMIDrive Rebates & Nighttime Savings"),
    ("bge-evsmart-maryland-charger-rebate", "bge evsmart ev charger rebate maryland", "BGE EVsmart Residential & Multifamily Charger Rebates in Maryland"),
    ("pepco-dc-and-maryland-ev-smart-credits", "pepco ev charger rebate dc maryland", "Pepco Whole-House & Off-Peak EV Credit Programs"),
    ("pseg-new-jersey-ev-charger-make-ready", "pseg ev charger rebate new jersey", "PSE&G NJ $1,500 Make-Ready Utility Credit & Off-Peak Rate"),
    ("austin-energy-plug-in-everywhere-4-dollar-pass", "austin energy plug in everywhere pass", "Austin Energy's Unlimited Public Level 2 Pass: Unbeatable Apartment Value"),
    ("smud-sacramento-ev-charger-rebate-and-rate", "smud sacramento ev charger rebate", "SMUD Sacramento $0.11/kWh Off-Peak Rate & Charger Incentives"),
    ("aps-and-srp-arizona-ev-charger-rebates", "aps srp arizona ev charger rebate", "APS & SRP Arizona EV Charger Rebates & Super Off-Peak Windows"),
    ("nv-energy-ev-tou-and-charger-incentives", "nv energy ev charger incentive", "NV Energy Nevada EV Time-of-Use & Multifamily Programs"),
    ("pge-oregon-multifamily-ev-charging-fund", "portland general electric ev charger rebate", "PGE Oregon Multifamily EV Charging Grants & Off-Peak Incentives"),
    ("dominion-energy-virginia-ev-charger-program", "dominion energy virginia ev charger rebate", "Dominion Energy Virginia EV Charger Rewards & Time-of-Use Plan"),
    ("national-grid-ev-off-peak-charging-rebate", "national grid ev off peak rebate", "National Grid NY/MA Off-Peak EV Charging Bill Credits"),
    ("rmp-utah-wattsmart-ev-charger-rebate", "rocky mountain power ev charger rebate", "Rocky Mountain Power Utah Wattsmart EV Charger Rebates"),
    ("ladwp-los-angeles-used-ev-and-charger-rebate", "ladwp ev charger rebate los angeles", "LADWP Los Angeles $1,000+ EV Charger & Apartment Rebates"),
    ("sdge-power-your-drive-apartments", "sdge power your drive apartments", "SDG&E Power Your Drive for Apartments & San Diego TOU-EV5"),
    ("how-state-kwh-public-charging-excise-taxes-work", "state public ev charging kwh excise tax", "New State Public kWh Excise Taxes: What $0.03/kWh Adds to DCFC"),
    ("phev-annual-state-fee-penalty-vs-gas-tax", "phev annual state registration fee fairness", "Why Flat $150–$200 State PHEV Fees Double-Tax Plug-In Hybrids"),
    ("irs-form-8911-step-by-step-for-ev-chargers", "irs form 8911 ev charger tax credit", "IRS Form 8911 Guide: Claiming Eligible EVSE Costs on Your Return"),
    ("energy-star-requirement-for-utility-ev-rebates", "energy star ev charger rebate requirement", "Why Utilities Require ENERGY STAR & UL-Listed Chargers for Rebates"),
    ("managed-charging-telematics-vs-smart-wallbox", "utility managed charging vehicle telematics vs wallbox", "Vehicle Telematics vs. Smart Wallbox: How Utilities Track Off-Peak"),
    ("employer-ev-charging-benefit-tax-rules", "employer free ev charging tax benefit", "Workplace Free EV Charging: Commuter Perks & Tax Treatment"),
    ("state-ev-fee-cents-per-mile-equivalent-calculator", "state ev fee cents per mile equivalent", "Converting a $200 Annual EV State Fee Into Cents Per Mile"),
    ("used-ev-tax-credit-savings-vs-charging-costs", "used ev federal savings vs public charging cost", "How Used EV Price Discounts Offset 5 Years of Public Charging"),
    ("california-lcfs-clean-fuel-reward-charging-impact", "california clean fuel credits ev charging", "How Clean Fuel Standards Subsidize Apartment Charging in CA, OR & WA"),
    ("new-york-ev-make-ready-apartment-guide", "nyserda ev make ready apartment program", "NYSERDA Charge Ready NY 2.0 Incentives for Condos & Workplaces"),
    ("colorado-ev-charging-incentives-for-condos", "colorado ev charging grants condos apartments", "Charge Ahead Colorado Grants for Multi-Unit Apartment Complexes"),
    ("massachusetts-mass-ev-apartments-incentive", "massachusetts apartment ev charger grants", "MassEVIP Multi-Unit Dwelling Grants for Massachusetts Renters"),
]
for slug, kw, title in REBATE_EXTRA:
    add_entry(slug, "ev-charging-rebates-and-incentives", False, False, kw, "rebate-and-policy", title,
              f"US incentive and fee breakdown covering {kw} for EV drivers, renters, and property owners.",
              ["chargepoint-home-flex-nema-14-50", "emporia-level-2-ev-charger-48a"])

# ==============================================================================
# 200 EXCLUSIVE TRANSACTIONAL AMAZON PAGES (Silos 10–13, isTransactional = True)
# ==============================================================================

# 10. SILO 10: portable-ev-chargers (60 pages)
# Top 40 unique vehicle models matched to exact portable charger picks
PORTABLE_VEHICLES = UNIQ_BEVS[:28] + UNIQ_PHEVS[:12]
for v in PORTABLE_VEHICLES:
    if v["nativePort"] == "NACS":
        pids = ["lectron-level-1-2-portable-nacs", "lenz-level-2-portable-nacs-40a", "evdance-portable-nacs-32a", "seguma-nacs-level2-40a", "lectron-15a-level1-nacs"]
    elif v["powertrain"] == "PHEV":
        pids = ["schumacher-sc1455-level1-2", "lectron-15a-level1-j1772-budget", "vevor-portable-evse-16a-phev", "megear-skysword-l1-l2-16a", "lectron-level-1-2-portable-j1772-40a"]
    else:
        pids = ["lectron-level-1-2-portable-j1772-40a", "j-plus-booster-2-portable-evse", "dewalt-portable-ev-charger-32a", "grizzl-e-mini-connect-40a", "ampure-go-gen2-portable-evse"]
    add_entry(
        slug=f"best-portable-ev-charger-for-{v['slug']}",
        pillar="portable-ev-chargers",
        is_pillar=False,
        is_transactional=True,
        primary_kw=f"best portable ev charger for {v['name'].lower()}",
        intent="transactional-portable-by-model",
        title=f"Best Portable EV Chargers for {v['name']} (120V/240V)",
        angle=f"Amazon buyer guide comparing dual-voltage portable EV chargers matched to the {v['name']}'s {v['nativePort']} port and {v['maxAcKw']} kW onboard limit.",
        prod_ids=pids,
        vehicle_slug=v["slug"],
    )

PORTABLE_EXTRA = [
    ("best-ul-listed-portable-ev-chargers-for-apartments", "best ul listed portable ev charger for apartments", "Best UL-Listed Portable EV Chargers for Apartment & Condo Garages", ["j-plus-booster-2-portable-evse", "dewalt-portable-ev-charger-32a", "ampure-go-gen2-portable-evse", "grizzl-e-mini-connect-40a"]),
    ("best-dual-voltage-120v-240v-portable-ev-chargers", "best dual voltage portable ev charger", "Best Dual-Voltage 120V/240V Portable EV Chargers on Amazon", ["lectron-level-1-2-portable-j1772-40a", "j-plus-booster-2-portable-evse", "dewalt-portable-ev-charger-32a", "tera-portable-ev-charger-40a-etl"]),
    ("best-level-1-120v-ev-chargers-for-apartments", "best level 1 120v ev charger for apartments", "Best 120V Level 1 Portable EV Chargers for Standard Outlets", ["lectron-15a-level1-j1772-budget", "lectron-15a-level1-nacs", "schumacher-sc1455-level1-2", "megear-skysword-l1-l2-16a"]),
    ("best-24a-dryer-outlet-nema-14-30-ev-chargers", "best 24a nema 14-30 dryer outlet ev charger", "Best 24A NEMA 14-30 Dryer-Outlet EV Chargers for Rentals", ["splitvolt-nema-14-30-ev-charger", "grizzl-e-mini-connect-40a", "mustart-travelmaster-32a-kits", "nema-14-30-to-14-50-ev-adapter"]),
    ("best-nema-10-30-3-prong-dryer-ev-chargers", "best nema 10-30 ev charger 3 prong", "Best NEMA 10-30 3-Prong Dryer EV Chargers for Older Duplexes", ["splitvolt-nema-10-30-ev-charger", "mustart-travelmaster-32a-kits", "nema-10-30-to-14-50-ev-adapter", "grizzl-e-mini-connect-40a"]),
    ("best-nema-6-20-16a-240v-ev-chargers", "best nema 6-20 16a ev charger", "Best NEMA 6-20 (240V 16A) Portable Chargers for Workshop Outlets", ["godigital-nema-6-20-16a-l2", "megear-skysword-l1-l2-16a", "schumacher-sc1455-level1-2", "nema-6-20-to-14-50-ev-adapter"]),
    ("best-40-amp-portable-level-2-ev-chargers", "best 40 amp portable level 2 ev charger", "Best 40-Amp Portable Level 2 EV Chargers (9.6 kW Continuous)", ["lectron-level-1-2-portable-j1772-40a", "grizzl-e-mini-connect-40a", "tera-portable-ev-charger-40a-etl", "shell-portable-ev-charger-40a"]),
    ("best-32-amp-portable-level-2-ev-chargers", "best 32 amp portable level 2 ev charger", "Best 32-Amp Portable Level 2 EV Chargers for 40A Circuits", ["dewalt-portable-ev-charger-32a", "ampure-go-gen2-portable-evse", "bougerv-level-2-portable-32a", "aimiler-portable-evse-32a-wifi"]),
    ("best-16-amp-portable-chargers-for-phevs", "best 16 amp portable charger for plug in hybrid", "Best 16-Amp Portable Chargers for Plug-In Hybrids (PHEVs)", ["schumacher-sc1455-level1-2", "vevor-portable-evse-16a-phev", "megear-skysword-l1-l2-16a", "godigital-nema-6-20-16a-l2"]),
    ("best-nacs-portable-chargers-for-tesla", "best portable nacs charger for tesla", "Best Portable NACS Chargers & Mobile Connector Alternatives", ["lectron-level-1-2-portable-nacs", "lenz-level-2-portable-nacs-40a", "evdance-portable-nacs-32a", "seguma-nacs-level2-40a"]),
    ("best-portable-ev-chargers-with-delay-timer-for-tou", "best portable ev charger with delay timer", "Best Portable EV Chargers With Hardware/App Delay Timers", ["grizzl-e-mini-connect-40a", "bougerv-level-2-portable-32a", "aimiler-portable-evse-32a-wifi", "tera-portable-ev-charger-40a-etl"]),
    ("best-extra-long-25-to-30-ft-portable-ev-chargers", "best 25 ft 30 ft portable ev charger", "Best 25-to-30-Foot Long-Cable Portable EV Chargers", ["shell-portable-ev-charger-40a", "dewalt-portable-ev-charger-32a", "schumacher-sc1455-level1-2", "vevor-portable-evse-16a-phev"]),
    ("best-cold-weather-waterproof-portable-ev-chargers", "best waterproof cold weather portable ev charger", "Best Waterproof IP66/IP67 Portable EV Chargers for Winter Lots", ["j-plus-booster-2-portable-evse", "grizzl-e-mini-connect-40a", "ampure-go-gen2-portable-evse", "tera-portable-ev-charger-40a-etl"]),
    ("j-plus-booster-2-vs-dewalt-32a-portable-ev-charger", "j plus booster 2 vs dewalt portable ev charger", "J+ Booster 2 vs. DeWalt 32A Portable EV Charger Comparison", ["j-plus-booster-2-portable-evse", "dewalt-portable-ev-charger-32a", "ampure-go-gen2-portable-evse", "grizzl-e-mini-connect-40a"]),
    ("lectron-40a-vs-grizzl-e-mini-connect-portable", "lectron 40a vs grizzl e mini connect", "Lectron 40A Portable vs. Grizzl-E Mini Connect: Which to Buy?", ["lectron-level-1-2-portable-j1772-40a", "grizzl-e-mini-connect-40a", "tera-portable-ev-charger-40a-etl", "dewalt-portable-ev-charger-32a"]),
    ("schumacher-sc1455-vs-lectron-15a-level-1-charger", "schumacher sc1455 vs lectron level 1 charger", "Schumacher SC1455 vs. Lectron Level 1: Best Budget Cordset?", ["schumacher-sc1455-level1-2", "lectron-15a-level1-j1772-budget", "vevor-portable-evse-16a-phev", "megear-skysword-l1-l2-16a"]),
    ("lenz-40a-nacs-vs-lectron-nacs-portable-charger", "lenz 40a nacs vs lectron nacs portable charger", "LENZ 40A NACS vs. Lectron Portable NACS: Travel Charger Showdown", ["lenz-level-2-portable-nacs-40a", "lectron-level-1-2-portable-nacs", "evdance-portable-nacs-32a", "seguma-nacs-level2-40a"]),
    ("best-adjustable-amperage-portable-ev-chargers", "best adjustable amperage portable ev charger", "Best Adjustable-Amp (8A–40A) Portable EV Chargers for Old Wiring", ["grizzl-e-mini-connect-40a", "bougerv-level-2-portable-32a", "aimiler-portable-evse-32a-wifi", "j-plus-booster-2-portable-evse"]),
    ("best-rv-park-and-camping-portable-ev-chargers", "best rv park portable ev charger", "Best Portable EV Chargers & NEMA Adapters for RV Parks & Trips", ["mustart-travelmaster-32a-kits", "grizzl-e-mini-connect-40a", "tt-30p-to-14-50r-ev-adapter", "j-plus-booster-2-portable-evse"]),
    ("best-wifi-app-portable-ev-chargers-kwh-tracking", "best wifi portable ev charger kwh tracking", "Best Wi-Fi Portable EV Chargers With kWh Cost-Tracking Apps", ["grizzl-e-mini-connect-40a", "aimiler-portable-evse-32a-wifi", "tera-portable-ev-charger-40a-etl", "lectron-level-1-2-portable-j1772-40a"]),
]
for slug, kw, title, pids in PORTABLE_EXTRA:
    add_entry(slug, "portable-ev-chargers", False, True, kw, "transactional-portable-roundup", title,
              f"Transactional Amazon buyer comparison for {kw} with full amperage, NEMA plug, and UL certification specs.", pids)

# 11. SILO 11: nacs-and-j1772-charging-adapters (55 pages)
# 30 unique model-specific adapter guides + 25 adapter comparisons & NEMA cord guides
ADAPTER_CCS_MODELS = [v for v in UNIQ_BEVS if v["superchargerAccess"] == "adapter"][:30]
for v in ADAPTER_CCS_MODELS:
    add_entry(
        slug=f"best-nacs-to-ccs1-adapter-for-{v['slug']}",
        pillar="nacs-and-j1772-charging-adapters",
        is_pillar=False,
        is_transactional=True,
        primary_kw=f"best nacs to ccs1 adapter for {v['name'].lower()}",
        intent="transactional-nacs-adapter-model",
        title=f"Best NACS-to-CCS1 Supercharger Adapters for {v['name']}",
        angle=f"Amazon buyer guide to UL-2252 NACS-to-CCS1 DC fast charge adapters and Tesla Destination AC adapters compatible with the {v['name']} ({v['maxDcKw']} kW peak).",
        prod_ids=["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "amphenol-ford-gm-nacs-ccs1", "lectron-nacs-to-j1772-combo-kit", "lectron-tesla-to-j1772-48a"],
        vehicle_slug=v["slug"],
    )

ADAPTER_EXTRA = [
    ("lectron-vortex-vs-a2z-typhoon-pro-nacs-ccs1", "lectron vortex vs a2z typhoon pro", "Lectron Vortex Plug vs. A2Z Typhoon Pro: UL-2252 Adapter Test", ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "amphenol-ford-gm-nacs-ccs1", "evbase-nacs-to-ccs1-compact"]),
    ("best-ul-2252-certified-nacs-to-ccs1-adapters", "best ul 2252 nacs to ccs1 adapters", "Best UL-2252 NACS-to-CCS1 Adapters for Tesla Superchargers", ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "amphenol-ford-gm-nacs-ccs1", "lectron-nacs-to-j1772-combo-kit"]),
    ("best-tesla-to-j1772-destination-charger-adapters", "best tesla to j1772 adapter", "Best Tesla-to-J1772 Adapters (48A–80A) for Apartments & Hotels", ["lectron-tesla-to-j1772-48a", "lectron-tesla-to-j1772-80a", "a2z-stellar-nacs-to-j1772", "seguma-tesla-to-j1772-60a"]),
    ("lectron-48a-vs-a2z-stellar-tesla-to-j1772", "lectron 48a vs a2z stellar tesla to j1772", "Lectron 48A vs. A2Z Stellar 80A Tesla-to-J1772 Comparison", ["lectron-tesla-to-j1772-48a", "a2z-stellar-nacs-to-j1772", "lectron-tesla-to-j1772-80a", "seguma-tesla-to-j1772-60a"]),
    ("best-j1772-to-tesla-nacs-adapters-with-lock", "best j1772 to tesla nacs adapter with lock", "Best J1772-to-NACS Adapters & Anti-Theft Lock Rings", ["j1772-to-nacs-lock-combo", "lectron-j1772-to-tesla-80a", "nacs-charger-lock-ring-2pk", "a2z-stellar-nacs-to-j1772"]),
    ("best-ccs1-to-tesla-nacs-adapters", "best ccs1 to tesla nacs adapter", "Best CCS1-to-Tesla/NACS Adapters for Electrify America & EVgo", ["tesla-ccs1-to-nacs-adapter", "a2z-thunderstorm-ccs1-to-nacs", "j1772-to-nacs-lock-combo", "nacs-ccs1-adapter-hard-case"]),
    ("lectron-ccs1-to-tesla-vs-a2z-thunderstorm", "lectron ccs1 to tesla vs a2z thunderstorm", "Lectron CCS1-to-NACS vs. A2Z Thunderstorm: Which Fast Adapter?", ["tesla-ccs1-to-nacs-adapter", "a2z-thunderstorm-ccs1-to-nacs", "nacs-ccs1-adapter-hard-case", "j1772-to-nacs-lock-combo"]),
    ("best-dual-ac-dc-nacs-adapter-bundles", "best nacs to ccs1 and j1772 adapter kit", "Best Dual AC + DC NACS Adapter Bundles for CCS1 Road Trips", ["lectron-nacs-to-j1772-combo-kit", "lectron-vortex-nacs-to-ccs1", "lectron-tesla-to-j1772-48a", "nacs-ccs1-adapter-hard-case"]),
    ("best-80a-high-power-tesla-to-j1772-adapters", "best 80a tesla to j1772 adapter", "Best 80-Amp Tesla-to-J1772 Adapters for Lightning & Silverado EV", ["lectron-tesla-to-j1772-80a", "a2z-stellar-nacs-to-j1772", "seguma-tesla-to-j1772-60a", "lectron-tesla-to-j1772-48a"]),
    ("best-nema-14-30-to-14-50-ev-adapter-cords", "best nema 14-30 to 14-50 ev adapter", "Best NEMA 14-30P to 14-50R EV Adapter Cords (10 AWG Copper)", ["nema-14-30-to-14-50-ev-adapter", "nema-14-50-splitter-smart-dryer", "splitvolt-nema-14-30-ev-charger", "mustart-travelmaster-32a-kits"]),
    ("best-nema-10-30-to-14-50-ev-adapter-cords", "best nema 10-30 to 14-50 ev adapter", "Best NEMA 10-30P to 14-50R EV Adapter Cords for 3-Prong Dryers", ["nema-10-30-to-14-50-ev-adapter", "splitvolt-nema-10-30-ev-charger", "nema-14-30-to-14-50-ev-adapter", "mustart-travelmaster-32a-kits"]),
    ("best-smart-dryer-splitters-for-apartment-ev-charging", "best smart dryer splitter ev charger", "Best Auto-Switching Smart Dryer Splitters for Apartments", ["nema-14-50-splitter-smart-dryer", "nema-14-30-to-14-50-ev-adapter", "splitvolt-nema-14-30-ev-charger", "rexing-nema-14-50-rv-outlet-box"]),
    ("best-nema-6-20-to-14-50-ev-adapters", "best nema 6-20 to 14-50 ev adapter", "Best NEMA 6-20 to 14-50 EV Adapters for 20A Garage Outlets", ["nema-6-20-to-14-50-ev-adapter", "godigital-nema-6-20-16a-l2", "nema-14-30-to-14-50-ev-adapter", "megear-skysword-l1-l2-16a"]),
    ("best-tt-30-to-14-50-ev-adapters-for-rv-parks", "best tt-30 to 14-50 ev charging adapter", "Best EV-Wired NEMA TT-30 to 14-50 Adapters for Campgrounds", ["tt-30p-to-14-50r-ev-adapter", "mustart-travelmaster-32a-kits", "nema-14-30-to-14-50-ev-adapter", "nema-14-50-extension-cord-25ft"]),
    ("best-ev-charger-lock-rings-for-public-stations", "best ev charger lock ring public charging", "Best Anti-Unplugging Charger Lock Rings for Public L2 Stalls", ["nacs-charger-lock-ring-2pk", "j1772-to-nacs-lock-combo", "a2z-stellar-nacs-to-j1772", "ev-charger-lockbox-steel-outdoor"]),
    ("best-tesla-to-j1772-adapters-for-phevs", "best tesla to j1772 adapter for phev", "Best Tesla Destination Charger Adapters for Plug-In Hybrids", ["lectron-tesla-to-j1772-48a", "seguma-tesla-to-j1772-60a", "a2z-stellar-nacs-to-j1772", "schumacher-sc1455-level1-2"]),
    ("best-adapters-for-hyundai-kia-800v-superchargers", "best nacs to ccs1 adapter for hyundai kia 800v", "Best NACS-to-CCS1 Adapters for Hyundai Ioniq 5 & Kia EV6/EV9", ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "amphenol-ford-gm-nacs-ccs1", "lectron-nacs-to-j1772-combo-kit"]),
    ("best-adapters-for-porsche-audi-bmw-nacs-access", "best nacs adapter for bmw porsche audi", "Best NACS Adapters for BMW, Porsche, Audi & Mercedes EVs", ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "lectron-tesla-to-j1772-48a", "nacs-ccs1-adapter-hard-case"]),
    ("best-ev-grade-nema-14-50-outlet-enclosures", "best heavy duty ev grade nema 14-50 outlet box", "Best EV-Grade Outdoor NEMA 14-50 Outlet Boxes for Rentals", ["rexing-nema-14-50-rv-outlet-box", "nema-14-50-extension-cord-25ft", "ev-charger-lockbox-steel-outdoor", "eaton-smart-breaker-ev-submeter"]),
    ("best-nacs-to-ccs1-adapters-for-nissan-ariya-and-vw-id4", "best nacs adapter for nissan ariya and vw id4", "Best NACS Supercharger Adapters for Nissan Ariya & VW ID.4", ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "evbase-nacs-to-ccs1-compact", "lectron-tesla-to-j1772-48a"]),
    ("best-nacs-adapters-for-honda-prologue-and-acura-zdx", "best nacs adapter for honda prologue acura zdx", "Best NACS Supercharger Adapters for Honda Prologue & Acura ZDX", ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "amphenol-ford-gm-nacs-ccs1", "lectron-nacs-to-j1772-combo-kit"]),
    ("best-nacs-adapters-for-volvo-polestar-evs", "best nacs adapter for volvo polestar", "Best NACS Supercharger Adapters for Volvo EX30/EX40 & Polestar", ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "lectron-tesla-to-j1772-48a", "nacs-ccs1-adapter-hard-case"]),
    ("best-compact-nacs-adapters-for-city-apartments", "best compact ev charging adapters glovebox", "Most Compact EV Adapters to Keep in an Apartment Glovebox", ["a2z-stellar-nacs-to-j1772", "evbase-nacs-to-ccs1-compact", "lectron-j1772-to-tesla-80a", "nacs-ccs1-adapter-hard-case"]),
    ("best-adapters-for-nissan-leaf-apartment-charging", "best charging adapters for nissan leaf", "Best Charging Adapters for Nissan Leaf (Tesla L2 & Dryer Plugs)", ["lectron-tesla-to-j1772-48a", "seguma-tesla-to-j1772-60a", "nema-14-30-to-14-50-ev-adapter", "splitvolt-nema-14-30-ev-charger"]),
    ("best-adapters-for-lucid-air-supercharging", "best nacs adapter for lucid air", "Best NACS Charging Adapters for Lucid Air (Supercharger & L2)", ["lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1", "lectron-tesla-to-j1772-80a", "nacs-ccs1-adapter-hard-case"]),
]
for slug, kw, title, pids in ADAPTER_EXTRA:
    add_entry(slug, "nacs-and-j1772-charging-adapters", False, True, kw, "transactional-adapter-guide", title,
              f"Amazon transactional guide comparing {kw} by amperage, thermal protection, and safety certifications.", pids)

# 12. SILO 12: level-2-chargers-and-extension-cables (45 pages)
L2_PAGES = [
    ("best-plug-in-nema-14-50-level-2-ev-chargers", "best plug in nema 14-50 level 2 ev charger", "Best Plug-In NEMA 14-50 Level 2 EV Chargers You Can Take When Moving", ["chargepoint-home-flex-nema-14-50", "emporia-level-2-ev-charger-48a", "grizzl-e-classic-nema-14-50", "wallbox-pulsar-plus-40a"]),
    ("best-smart-wifi-level-2-chargers-for-tou-rates", "best smart level 2 ev charger time of use", "Best Smart Wi-Fi Level 2 Chargers for Utility Time-of-Use Rates", ["chargepoint-home-flex-nema-14-50", "emporia-level-2-ev-charger-48a", "wallbox-pulsar-plus-40a", "autel-maxicharger-lite-40a"]),
    ("chargepoint-home-flex-vs-emporia-level-2", "chargepoint home flex vs emporia ev charger", "ChargePoint Home Flex vs. Emporia Level 2: Which Saves More?", ["chargepoint-home-flex-nema-14-50", "emporia-level-2-ev-charger-48a", "grizzl-e-classic-nema-14-50", "wallbox-pulsar-plus-40a"]),
    ("emporia-vs-grizzl-e-classic-level-2-charger", "emporia vs grizzl e classic ev charger", "Emporia Smart L2 vs. Grizzl-E Classic: App Control vs. Ruggedness", ["emporia-level-2-ev-charger-48a", "grizzl-e-classic-nema-14-50", "autel-maxicharger-lite-40a", "chargepoint-home-flex-nema-14-50"]),
    ("wallbox-pulsar-plus-vs-autel-maxicharger", "wallbox pulsar plus vs autel maxicharger", "Wallbox Pulsar Plus vs. Autel MaxiCharger for Condo Garages", ["wallbox-pulsar-plus-40a", "autel-maxicharger-lite-40a", "emporia-level-2-ev-charger-48a", "chargepoint-home-flex-nema-14-50"]),
    ("best-nacs-level-2-home-and-townhome-chargers", "best nacs level 2 ev charger", "Best Native NACS Level 2 Chargers for Home & Townhome Garages", ["chargepoint-home-flex-nacs", "emporia-level-2-nacs", "tesla-universal-wall-connector-l2", "a2z-nacs-extension-cable-16ft"]),
    ("best-rfid-locked-ev-chargers-for-shared-garages", "best rfid locked ev charger shared garage", "Best RFID-Locked & Tamper-Proof Level 2 Chargers for Shared Lots", ["autel-maxicharger-lite-40a", "ev-charger-lockbox-steel-outdoor", "wallbox-pulsar-plus-40a", "eaton-smart-breaker-ev-submeter"]),
    ("best-cold-weather-outdoor-level-2-ev-chargers", "best outdoor cold weather level 2 ev charger", "Best Outdoor NEMA 4/4X Level 2 Chargers for Snow & Sub-Zero Lots", ["grizzl-e-classic-nema-14-50", "emporia-level-2-ev-charger-48a", "chargepoint-home-flex-nema-14-50", "wallbox-pulsar-plus-40a"]),
    ("best-j1772-ev-extension-cables-20ft-and-40ft", "best j1772 ev charger extension cable", "Best Heavy-Duty 20-Ft & 40-Ft J1772 EV Extension Cables", ["ev-j1772-extension-cable-20ft", "lectron-j1772-extension-40ft", "nema-14-50-extension-cord-25ft", "teslamobile-wall-holster-organizer"]),
    ("best-nacs-tesla-extension-cables-for-apartments", "best nacs tesla extension cable", "Best NACS Level 2 Extension Cables for Tight Apartment Stalls", ["a2z-nacs-extension-cable-16ft", "nema-14-50-extension-cord-25ft", "chargepoint-home-flex-nacs", "teslamobile-wall-holster-organizer"]),
    ("best-50-amp-nema-14-50-ev-extension-cords", "best 50 amp nema 14-50 ev extension cord", "Best 50-Amp NEMA 14-50 Extension Cords (6/8 AWG Heavy Copper)", ["nema-14-50-extension-cord-25ft", "ev-j1772-extension-cable-20ft", "rexing-nema-14-50-rv-outlet-box", "weatherproof-ev-cord-pass-door-seal"]),
    ("best-outdoor-steel-ev-charger-lockboxes", "best outdoor ev charger lockbox enclosure", "Best Weatherproof Steel EV Charger Lockboxes for Assigned Spots", ["ev-charger-lockbox-steel-outdoor", "autel-maxicharger-lite-40a", "grizzl-e-classic-nema-14-50", "teslamobile-wall-holster-organizer"]),
    ("best-sidewalk-and-driveway-ev-cable-protector-ramps", "best sidewalk ev charging cable protector ramp", "Best Sidewalk & Driveway EV Cable Protector Ramps (Trip-Free)", ["driveway-sidewalk-cable-ramp-2pk", "weatherproof-ev-cord-pass-door-seal", "lectron-cable-management-overhead", "ev-j1772-extension-cable-20ft"]),
    ("best-kwh-submeters-for-landlord-ev-billing", "best ev charging kwh submeter for landlords", "Best 240V & 120V kWh Meters to Split EV Electricity With Landlords", ["eaton-smart-breaker-ev-submeter", "kill-a-watt-120v-ev-meter", "emporia-level-2-ev-charger-48a", "autel-maxicharger-lite-40a"]),
    ("best-under-garage-door-ev-cable-protectors", "best garage door ev cable protector", "Best Under-Garage-Door EV Cable Protectors for Townhome Driveways", ["weatherproof-ev-cord-pass-door-seal", "driveway-sidewalk-cable-ramp-2pk", "ev-j1772-extension-cable-20ft", "teslamobile-wall-holster-organizer"]),
    ("best-ev-charger-cable-holsters-and-wall-organizers", "best ev charger cable holster wall mount", "Best EV Nozzle Holsters & Wall Cable Organizers for Tight Garages", ["teslamobile-wall-holster-organizer", "ev-charger-lockbox-steel-outdoor", "lectron-cable-management-overhead", "fireproof-ev-cable-storage-bag"]),
    ("best-universal-nacs-plus-j1772-wall-connectors", "best universal nacs and j1772 level 2 charger", "Best Universal NACS + J1772 Wall Connectors for Mixed-EV Households", ["tesla-universal-wall-connector-l2", "chargepoint-home-flex-nacs", "emporia-level-2-nacs", "lectron-tesla-to-j1772-48a"]),
    ("best-energy-star-level-2-chargers-for-utility-rebates", "best energy star level 2 ev chargers for rebates", "Best ENERGY STAR Level 2 Chargers Eligible for US Utility Rebates", ["chargepoint-home-flex-nema-14-50", "emporia-level-2-ev-charger-48a", "wallbox-pulsar-plus-40a", "autel-maxicharger-lite-40a"]),
    ("best-compact-wallbox-chargers-for-narrow-garages", "best compact level 2 ev charger narrow garage", "Smallest Level 2 Wallbox Chargers for Tight Condo Columns", ["wallbox-pulsar-plus-40a", "emporia-level-2-ev-charger-48a", "grizzl-e-mini-connect-40a", "teslamobile-wall-holster-organizer"]),
    ("best-48-amp-level-2-ev-chargers-for-large-suvs", "best 48 amp level 2 ev charger", "Best 48-Amp Level 2 Chargers for 100+ kWh Electric Trucks & SUVs", ["emporia-level-2-ev-charger-48a", "chargepoint-home-flex-nema-14-50", "tesla-universal-wall-connector-l2", "emporia-level-2-nacs"]),
    ("best-budget-level-2-ev-chargers-under-400", "best budget level 2 ev charger ul listed", "Best Budget UL-Listed Level 2 EV Chargers on Amazon", ["grizzl-e-classic-nema-14-50", "emporia-level-2-ev-charger-48a", "dewalt-portable-ev-charger-32a", "tera-portable-ev-charger-40a-etl"]),
    ("best-20ft-vs-40ft-j1772-extension-cables", "20 ft vs 40 ft j1772 extension cable", "20-Ft vs. 40-Ft J1772 Extension Cables: Reach vs. Voltage Drop", ["ev-j1772-extension-cable-20ft", "lectron-j1772-extension-40ft", "nema-14-50-extension-cord-25ft", "driveway-sidewalk-cable-ramp-2pk"]),
    ("best-level-2-chargers-for-208v-apartment-buildings", "best level 2 ev charger for 208v apartment", "Best Level 2 Chargers Compatible With 208V Apartment Panels", ["chargepoint-home-flex-nema-14-50", "wallbox-pulsar-plus-40a", "autel-maxicharger-lite-40a", "tesla-universal-wall-connector-l2"]),
    ("best-level-2-chargers-for-two-ev-shared-circuits", "best power sharing level 2 ev chargers", "Best Power-Sharing Level 2 Chargers for Two-EV Rental Garages", ["wallbox-pulsar-plus-40a", "tesla-universal-wall-connector-l2", "nema-14-50-splitter-smart-dryer", "emporia-level-2-ev-charger-48a"]),
]
# Add 21 unique vehicle-specific Level 2 + extension cable guides -> 24 + 21 = 45 total
for v in (UNIQ_BEVS[:16] + UNIQ_PHEVS[:5]):
    if v["nativePort"] == "NACS":
        pids = ["chargepoint-home-flex-nacs", "emporia-level-2-nacs", "tesla-universal-wall-connector-l2", "a2z-nacs-extension-cable-16ft", "nema-14-50-extension-cord-25ft"]
    else:
        pids = ["chargepoint-home-flex-nema-14-50", "emporia-level-2-ev-charger-48a", "grizzl-e-classic-nema-14-50", "ev-j1772-extension-cable-20ft", "wallbox-pulsar-plus-40a"]
    add_entry(
        slug=f"best-level-2-charger-for-{v['slug']}",
        pillar="level-2-chargers-and-extension-cables",
        is_pillar=False,
        is_transactional=True,
        primary_kw=f"best level 2 charger for {v['name'].lower()}",
        intent="transactional-l2-by-model",
        title=f"Best Level 2 Chargers & Cables for {v['name']}",
        angle=f"Amazon buyer guide to plug-in Level 2 chargers and extension cords matched to the {v['name']}'s {v['maxAcKw']} kW onboard charger and {v['nativePort']} port.",
        prod_ids=pids,
        vehicle_slug=v["slug"],
    )
for slug, kw, title, pids in L2_PAGES:
    add_entry(slug, "level-2-chargers-and-extension-cables", False, True, kw, "transactional-l2-gear", title,
              f"Amazon transactional buying guide for {kw} focused on apartment, condo, and rental compatibility.", pids)

# 13. SILO 13: ev-apartment-and-road-trip-accessories (40 pages)
ACC_PAGES = [
    ("best-12v-lithium-jump-starters-for-evs-and-phevs", "best 12v jump starter for electric car", "Best 12V Lithium Jump Starters for EVs & Plug-In Hybrids", ["noco-boost-gb40-jump-starter", "ev-emergency-blanket-roadtrip-kit", "slime-ev-flat-tire-repair-kit", "fanttik-x8-apex-tire-inflator"]),
    ("best-portable-tire-inflators-for-ev-efficiency", "best portable tire inflator for ev", "Best Cordless Tire Inflators to Protect EV Range & Tire Wear", ["fanttik-x8-apex-tire-inflator", "astroai-cordless-tire-inflator", "digital-tire-tread-psi-gauge", "slime-ev-flat-tire-repair-kit"]),
    ("fanttik-x8-apex-vs-astroai-tire-inflator-for-evs", "fanttik x8 apex vs astroai tire inflator", "Fanttik X8 Apex vs. AstroAI L7: Best EV Glovebox Tire Pump?", ["fanttik-x8-apex-tire-inflator", "astroai-cordless-tire-inflator", "digital-tire-tread-psi-gauge", "slime-ev-flat-tire-repair-kit"]),
    ("best-obd2-bluetooth-scanners-for-ev-abrp-and-soh", "best obd2 bluetooth scanner for ev abrp", "Best OBD2 Bluetooth Scanners for ABRP Live Routing & Battery SoH", ["obdlink-cx-obd2-abrp-scanner", "veepeak-obdcheck-ble-plus", "digital-tire-tread-psi-gauge", "kill-a-watt-120v-ev-meter"]),
    ("obdlink-cx-vs-veepeak-obdcheck-ble-for-evs", "obdlink cx vs veepeak obd2 ev", "OBDLink CX vs. Veepeak BLE+: Which EV Telemetry Scanner Wins?", ["obdlink-cx-obd2-abrp-scanner", "veepeak-obdcheck-ble-plus", "fanttik-x8-apex-tire-inflator", "kill-a-watt-120v-ev-meter"]),
    ("best-waterproof-snow-covers-for-ev-charge-ports", "best waterproof snow cover for ev charge port", "Best Waterproof Rain & Snow Covers for Street-Parked EV Ports", ["magnetic-ev-charge-port-cover", "aluminum-body-suction-port-cover", "fireproof-ev-cable-storage-bag", "ev-emergency-blanket-roadtrip-kit"]),
    ("magnetic-vs-suction-cup-ev-charge-port-covers", "magnetic vs suction cup ev charge port cover", "Magnetic vs. Suction-Cup Charge Port Covers (Steel vs. Aluminum)", ["magnetic-ev-charge-port-cover", "aluminum-body-suction-port-cover", "nacs-charger-lock-ring-2pk", "fireproof-ev-cable-storage-bag"]),
    ("best-ev-charging-cable-storage-bags-for-trunks", "best ev charging cable storage bag", "Best Waterproof & Fire-Retardant EV Cable Bags for Trunk/Frunk", ["fireproof-ev-cable-storage-bag", "nacs-ccs1-adapter-hard-case", "lectron-cable-management-overhead", "teslamobile-wall-holster-organizer"]),
    ("best-hard-cases-for-nacs-to-ccs1-adapters", "best hard case for nacs to ccs1 adapter", "Best Hard-Shell Storage Cases for NACS & CCS1 Charging Adapters", ["nacs-ccs1-adapter-hard-case", "fireproof-ev-cable-storage-bag", "lectron-vortex-nacs-to-ccs1", "a2z-typhoon-pro-nacs-to-ccs1"]),
    ("best-reflective-ev-sunshades-to-cut-ac-kwh-drain", "best ev sunshade to reduce cabin overheat drain", "Best Reflective EV Sunshades to Slash Summer A/C Vampire Drain", ["tesla-model-y-sunshade-thermal", "universal-ev-windshield-sunshade", "obdlink-cx-obd2-abrp-scanner", "fanttik-x8-apex-tire-inflator"]),
    ("best-flat-tire-repair-kits-for-spare-less-evs", "best flat tire repair kit for electric vehicle", "Best TPMS-Safe Flat Tire Repair Kits for Spare-Less EVs", ["slime-ev-flat-tire-repair-kit", "fanttik-x8-apex-tire-inflator", "astroai-cordless-tire-inflator", "digital-tire-tread-psi-gauge"]),
    ("best-digital-tire-pressure-gauges-for-heavy-evs", "best digital tire gauge for ev aero wheels", "Best Calibrated Tire Gauges for Deep EV Aero Wheel Covers", ["digital-tire-tread-psi-gauge", "fanttik-x8-apex-tire-inflator", "astroai-cordless-tire-inflator", "slime-ev-flat-tire-repair-kit"]),
    ("best-120v-inline-kwh-meters-for-ev-charging", "best 120v kwh meter for ev charging", "Best Inline 120V kWh Meters to Audit Level 1 Apartment Charging", ["kill-a-watt-120v-ev-meter", "eaton-smart-breaker-ev-submeter", "lectron-15a-level1-j1772-budget", "obdlink-cx-obd2-abrp-scanner"]),
    ("best-ev-cable-protective-sleeves-for-curbside-charging", "best ev charging cable protector sleeve", "Best Spiral Abrasion Sleeves for Rough Apartment Concrete Curbs", ["lectron-cable-management-overhead", "driveway-sidewalk-cable-ramp-2pk", "weatherproof-ev-cord-pass-door-seal", "fireproof-ev-cable-storage-bag"]),
    ("best-winter-roadside-emergency-kits-for-ev-drivers", "best winter emergency kit for electric car", "Best Winter Roadside Safety Kits for Cold-Weather EV Commuters", ["ev-emergency-blanket-roadtrip-kit", "noco-boost-gb40-jump-starter", "magnetic-ev-charge-port-cover", "fanttik-x8-apex-tire-inflator"]),
    ("best-must-have-accessories-for-apartment-ev-owners", "must have accessories for apartment ev owners", "10 Essential Amazon Accessories for Apartment EV Renters", ["fireproof-ev-cable-storage-bag", "noco-boost-gb40-jump-starter", "fanttik-x8-apex-tire-inflator", "magnetic-ev-charge-port-cover"]),
    ("best-ev-road-trip-emergency-kit-checklist", "best ev road trip emergency kit", "Complete EV Road Trip Kit: Adapters, Tire Pump, 12V Booster & Case", ["noco-boost-gb40-jump-starter", "fanttik-x8-apex-tire-inflator", "nacs-ccs1-adapter-hard-case", "slime-ev-flat-tire-repair-kit"]),
    ("best-accessories-for-tesla-model-y-apartment-owners", "best charging accessories for tesla model y apartment", "Best Charging & Range Accessories for Apartment Tesla Model Y Owners", ["tesla-model-y-sunshade-thermal", "aluminum-body-suction-port-cover", "j1772-to-nacs-lock-combo", "fanttik-x8-apex-tire-inflator"]),
    ("best-accessories-for-tesla-model-3-apartment-owners", "best charging accessories for tesla model 3 apartment", "Best Charging & Range Accessories for Apartment Tesla Model 3 Owners", ["tesla-model-y-sunshade-thermal", "nacs-charger-lock-ring-2pk", "aluminum-body-suction-port-cover", "fireproof-ev-cable-storage-bag"]),
    ("best-accessories-for-chevy-equinox-and-blazer-ev", "best accessories for chevy equinox and blazer ev", "Best Charging & Road-Trip Accessories for Chevy Equinox & Blazer EV", ["lectron-vortex-nacs-to-ccs1", "noco-boost-gb40-jump-starter", "fanttik-x8-apex-tire-inflator", "fireproof-ev-cable-storage-bag"]),
    ("best-accessories-for-hyundai-ioniq-5-and-kia-ev6", "best accessories for hyundai ioniq 5 and kia ev6", "Best Charging & 12V Backup Accessories for Ioniq 5 & Kia EV6", ["noco-boost-gb40-jump-starter", "lectron-vortex-nacs-to-ccs1", "obdlink-cx-obd2-abrp-scanner", "magnetic-ev-charge-port-cover"]),
    ("best-accessories-for-ford-mustang-mach-e-and-lightning", "best accessories for ford mustang mach e and lightning", "Best Charging & Winter Accessories for Mach-E & F-150 Lightning", ["aluminum-body-suction-port-cover", "lectron-vortex-nacs-to-ccs1", "fanttik-x8-apex-tire-inflator", "fireproof-ev-cable-storage-bag"]),
    ("best-accessories-for-rivian-r1s-and-r1t-owners", "best charging accessories for rivian r1s and r1t", "Best Charging & Tire Accessories for Rivian R1S & R1T", ["lectron-vortex-nacs-to-ccs1", "fanttik-x8-apex-tire-inflator", "nacs-ccs1-adapter-hard-case", "noco-boost-gb40-jump-starter"]),
    ("best-accessories-for-toyota-rav4-prime-and-prius-prime", "best charging accessories for toyota rav4 prime", "Best Charging & Trunk Accessories for Toyota RAV4 Prime & Prius Prime", ["schumacher-sc1455-level1-2", "fireproof-ev-cable-storage-bag", "noco-boost-gb40-jump-starter", "digital-tire-tread-psi-gauge"]),
    ("best-accessories-for-jeep-wrangler-4xe-owners", "best charging accessories for jeep wrangler 4xe", "Best Charging & Trail Accessories for Jeep Wrangler 4xe", ["lectron-level-1-2-portable-j1772-40a", "fanttik-x8-apex-tire-inflator", "noco-boost-gb40-jump-starter", "fireproof-ev-cable-storage-bag"]),
    ("best-accessories-for-chevy-bolt-ev-and-euv", "best charging accessories for chevy bolt ev and euv", "Best Charging & Efficiency Accessories for Chevy Bolt EV & EUV", ["obdlink-cx-obd2-abrp-scanner", "magnetic-ev-charge-port-cover", "lectron-vortex-nacs-to-ccs1", "fireproof-ev-cable-storage-bag"]),
    ("best-accessories-for-volkswagen-id4-owners", "best charging accessories for vw id4", "Best Charging & Winter Accessories for Volkswagen ID.4 Drivers", ["magnetic-ev-charge-port-cover", "lectron-vortex-nacs-to-ccs1", "noco-boost-gb40-jump-starter", "fanttik-x8-apex-tire-inflator"]),
    ("best-accessories-for-nissan-leaf-and-ariya", "best charging accessories for nissan leaf and ariya", "Best Charging & LeafSpy Accessories for Nissan Leaf & Ariya", ["veepeak-obdcheck-ble-plus", "magnetic-ev-charge-port-cover", "noco-boost-gb40-jump-starter", "fireproof-ev-cable-storage-bag"]),
    ("best-accessories-for-honda-prologue-owners", "best charging accessories for honda prologue", "Best Charging & Road-Trip Accessories for Honda Prologue", ["lectron-vortex-nacs-to-ccs1", "fireproof-ev-cable-storage-bag", "fanttik-x8-apex-tire-inflator", "universal-ev-windshield-sunshade"]),
    ("best-accessories-for-kia-ev9-family-road-trips", "best charging accessories for kia ev9", "Best Family Road-Trip & Charging Accessories for Kia EV9", ["lectron-vortex-nacs-to-ccs1", "fanttik-x8-apex-tire-inflator", "noco-boost-gb40-jump-starter", "nacs-ccs1-adapter-hard-case"]),
    ("best-accessories-for-bmw-i4-and-ix-owners", "best charging accessories for bmw i4 and ix", "Best Charging & Trunk Accessories for BMW i4, i5 & iX", ["lectron-vortex-nacs-to-ccs1", "nacs-ccs1-adapter-hard-case", "obdlink-cx-obd2-abrp-scanner", "digital-tire-tread-psi-gauge"]),
    ("best-accessories-for-volvo-ex30-and-ex40", "best charging accessories for volvo ex30 and ex40", "Best Charging & Winter Accessories for Volvo EX30 & EX40", ["lectron-vortex-nacs-to-ccs1", "magnetic-ev-charge-port-cover", "fireproof-ev-cable-storage-bag", "fanttik-x8-apex-tire-inflator"]),
    ("best-accessories-for-polestar-2-and-3", "best charging accessories for polestar 2 and 3", "Best Charging & Telemetry Accessories for Polestar 2 & 3", ["lectron-vortex-nacs-to-ccs1", "obdlink-cx-obd2-abrp-scanner", "nacs-ccs1-adapter-hard-case", "universal-ev-windshield-sunshade"]),
    ("best-accessories-for-chrysler-pacifica-hybrid", "best charging accessories for chrysler pacifica hybrid", "Best Family Charging & Safety Accessories for Pacifica Hybrid", ["schumacher-sc1455-level1-2", "fireproof-ev-cable-storage-bag", "fanttik-x8-apex-tire-inflator", "noco-boost-gb40-jump-starter"]),
    ("best-accessories-for-kia-sportage-and-hyundai-tucson-phev", "best charging accessories for sportage and tucson phev", "Best Apartment Charging Accessories for Sportage & Tucson PHEV", ["schumacher-sc1455-level1-2", "lectron-tesla-to-j1772-48a", "fireproof-ev-cable-storage-bag", "kill-a-watt-120v-ev-meter"]),
    ("best-accessories-for-subaru-solterra-and-toyota-bz4x", "best charging accessories for solterra and bz4x", "Best Charging & Winter Accessories for Subaru Solterra & Toyota bZ4X", ["lectron-tesla-to-j1772-48a", "magnetic-ev-charge-port-cover", "fanttik-x8-apex-tire-inflator", "noco-boost-gb40-jump-starter"]),
    ("best-accessories-for-cadillac-lyriq-owners", "best charging accessories for cadillac lyriq", "Best Charging & Adapter Accessories for Cadillac Lyriq", ["lectron-vortex-nacs-to-ccs1", "nacs-ccs1-adapter-hard-case", "fireproof-ev-cable-storage-bag", "digital-tire-tread-psi-gauge"]),
    ("best-accessories-for-genesis-gv60-and-gv70-ev", "best charging accessories for genesis gv60 and gv70", "Best Charging & Travel Accessories for Genesis GV60 & GV70 EV", ["lectron-vortex-nacs-to-ccs1", "obdlink-cx-obd2-abrp-scanner", "nacs-ccs1-adapter-hard-case", "universal-ev-windshield-sunshade"]),
    ("best-accessories-for-mercedes-eqb-and-eqe", "best charging accessories for mercedes eqb and eqe", "Best Charging & Road-Trip Accessories for Mercedes EQB & EQE", ["lectron-vortex-nacs-to-ccs1", "nacs-ccs1-adapter-hard-case", "fanttik-x8-apex-tire-inflator", "fireproof-ev-cable-storage-bag"]),
    ("best-accessories-for-audi-q4-and-q8-etron", "best charging accessories for audi q4 and q8 etron", "Best Charging & Adapter Accessories for Audi Q4 & Q8 e-tron", ["lectron-tesla-to-j1772-48a", "fireproof-ev-cable-storage-bag", "fanttik-x8-apex-tire-inflator", "universal-ev-windshield-sunshade"]),
]
for slug, kw, title, pids in ACC_PAGES:
    add_entry(slug, "ev-apartment-and-road-trip-accessories", False, True, kw, "transactional-accessories", title,
              f"Amazon transactional accessory guide for {kw} tailored to US apartment EV & PHEV drivers.", pids)

# Populate relatedPaths (4-5 valid intra-silo + cross-calculator links)
by_pillar: dict[str, list[dict]] = {}
for e in entries:
    by_pillar.setdefault(e["pillar"], []).append(e)

CALC_PATHS = [
    "/ev-cost-per-mile-calculator/",
    "/home-vs-public-charging-calculator/",
    "/ev-charging-membership-calculator/",
]

for e in entries:
    siblings = [x["path"] for x in by_pillar[e["pillar"]] if x["path"] != e["path"] and not x["isPillar"]]
    if e["isPillar"]:
        rels = siblings[:4] + [CALC_PATHS[0]]
    else:
        idx = next((i for i, x in enumerate(by_pillar[e["pillar"]]) if x["path"] == e["path"]), 0)
        hub_path = f"/{e['pillar']}/"
        picks = [hub_path]
        for off in (1, 2, 5):
            if siblings:
                cand = siblings[(idx + off) % len(siblings)]
                if cand not in picks:
                    picks.append(cand)
        c_idx = 2 if e["pillar"] == "public-charging-networks-and-memberships" else (1 if e["pillar"] in ("apartment-ev-charging-guides", "home-vs-public-charging-comparisons") else 0)
        picks.append(CALC_PATHS[c_idx])
        rels = picks[:5]
    e["relatedPaths"] = rels

out_path = DATA / "keyword_map.json"
out_path.write_text(json.dumps(entries, indent=2))

# Print breakdown
from collections import Counter
counts = Counter((e["pillar"], e["isPillar"], e["isTransactional"]) for e in entries)
print(f"Total entries written: {len(entries)}")
info_art = sum(1 for e in entries if not e["isPillar"] and not e["isTransactional"])
trans_art = sum(1 for e in entries if not e["isPillar"] and e["isTransactional"])
pillars = sum(1 for e in entries if e["isPillar"])
print(f"Pillars: {pillars} | Informational Articles: {info_art} | Transactional Pages: {trans_art}")
for cat in CATEGORIES:
    c = sum(1 for e in entries if e["pillar"] == cat["slug"] and not e["isPillar"])
    print(f"  {cat['slug']}: {c} (expected {cat['count']})")
