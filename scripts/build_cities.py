#!/usr/bin/env python3
"""Generates src/data/cities.json with 150 distinct US cities across all 50 states + DC for EVMileCost.com."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "src/data/cities.json"

# State-level realistic US EV charging & gas profile:
# stateCode: (utilityDefault, resKwh, touKwh, aptL2Kwh, dcfcKwh, gasGal, rightToCharge)
STATE_PROFILES = {
    "NY": ("Con Edison / National Grid", 0.24, 0.14, 0.34, 0.56, 3.55, "New York Real Property Law § 339-ll gives condo owners Right-to-Charge; NYC curbside FLO L2 poles serve renters."),
    "CA": ("PG&E / SCE / LADWP / SDG&E", 0.34, 0.21, 0.39, 0.58, 4.75, "California Civil Code § 1947.6 & § 4745 grant strong Right-to-Charge protections to both apartment tenants and condo owners."),
    "IL": ("ComEd / Ameren Illinois", 0.16, 0.08, 0.28, 0.50, 3.65, "Illinois EV Charging Act (2024) grants condo owners and many apartment tenants statutory Right-to-Charge access."),
    "TX": ("Oncor / CenterPoint / Austin Energy", 0.14, 0.09, 0.26, 0.46, 2.95, "No statewide tenant Right-to-Charge mandate; Texas retail electric choice lets eligible renters pick Free Nights EV plans."),
    "AZ": ("APS / SRP / TEP", 0.15, 0.09, 0.27, 0.48, 3.45, "Arizona law protects solar/HOA installations only partially; apartment renters rely heavily on APS/SRP EV TOU & retail DCFC."),
    "PA": ("PECO / Duquesne Light / PPL", 0.18, 0.11, 0.29, 0.52, 3.58, "Pennsylvania has no statewide tenant Right-to-Charge law; utility off-peak credits apply mainly to separately metered stalls."),
    "OH": ("AEP Ohio / Duke / FirstEnergy", 0.15, 0.10, 0.26, 0.47, 3.22, "Ohio has no statewide tenant Right-to-Charge statute; renters use municipal or workplace ChargePoint L2 hubs."),
    "NC": ("Duke Energy / Dominion", 0.14, 0.09, 0.25, 0.46, 3.12, "North Carolina condo/HOA rules remain discretionary; Duke Energy offers multifamily EVSE make-ready rebates for landlords."),
    "IN": ("AES Indiana / Duke Energy IN", 0.15, 0.10, 0.26, 0.47, 3.25, "Indiana relies on landlord approval; AES off-peak EV rates lower overnight charging if metered."),
    "WA": ("Seattle City Light / PSE / Avista", 0.13, 0.09, 0.24, 0.48, 4.25, "Washington RCW 64.34.395 & 64.90.513 give condo and HOA residents Right-to-Charge; hydro power keeps kWh rates low."),
    "CO": ("Xcel Energy / Colorado Springs Utilities", 0.15, 0.09, 0.26, 0.48, 3.30, "Colorado SB23-178 & HB1236 protect HOA/condo and tenant EV charging requests at tenant expense."),
    "DC": ("Pepco DC", 0.17, 0.11, 0.29, 0.52, 3.55, "DC Right-to-Charge rules and Pepco multifamily incentives expand shared garage L2 access."),
    "MA": ("Eversource / National Grid MA", 0.29, 0.21, 0.36, 0.57, 3.48, "Boston & Massachusetts Eversource Make-Ready grants fund apartment garage L2 stalls despite high baseline kWh rates."),
    "TN": ("NES / MLGW / KUB / EPB", 0.12, 0.10, 0.24, 0.45, 2.98, "TVA low wholesale power keeps Tennessee electricity among the cheapest in the US, creating huge EV vs. gas savings."),
    "MI": ("DTE Energy / Consumers Energy", 0.19, 0.12, 0.29, 0.50, 3.38, "DTE & Consumers overnight TOU plans cut home charging nearly in half; winter cold reduces real-world mi/kWh by 22%–28%."),
    "OR": ("Portland General Electric / Pacific Power", 0.16, 0.10, 0.27, 0.49, 4.05, "Oregon ORS 90.462 / 94.762 establishes formal Right-to-Charge rights for renters and condo owners."),
    "NV": ("NV Energy", 0.15, 0.09, 0.26, 0.49, 3.95, "NV Energy TOU EV rates drop overnight costs under $0.10/kWh; summer A/C adds ~13% energy draw."),
    "KY": ("LG&E / Kentucky Utilities", 0.13, 0.09, 0.24, 0.46, 3.05, "Low coal/gas baseline rates keep Kentucky EV costs low; limited statewide tenant Right-to-Charge protections."),
    "MD": ("BGE / Pepco Maryland", 0.18, 0.12, 0.30, 0.52, 3.42, "Maryland Real Property § 11-111.4 protects condo owners' EV charger rights; BGE EVsmart rebates support apartment L2."),
    "WI": ("We Energies / MG&E", 0.17, 0.10, 0.28, 0.49, 3.25, "We Energies & MG&E overnight EV schedules drop costs sharply; freezing winter commutes reduce EV range ~25%."),
    "NM": ("PNM", 0.14, 0.08, 0.25, 0.46, 3.18, "PNM Whole Home EV time-of-use rate keeps overnight charging near $0.08/kWh."),
    "MO": ("Evergy / Ameren Missouri", 0.13, 0.08, 0.25, 0.46, 3.02, "Evergy & Ameren off-peak EV rates make Midwest apartment charging economical where stalls exist."),
    "GA": ("Georgia Power", 0.14, 0.08, 0.26, 0.47, 3.08, "Georgia Power Plug-In EV overnight rate (~$0.07–$0.09/kWh) offers dramatic savings over public DCFC."),
    "NE": ("OPPD / LES", 0.12, 0.09, 0.24, 0.45, 3.12, "Public power districts in Nebraska provide stable ~$0.12/kWh residential rates."),
    "FL": ("FPL / Duke Energy FL / TECO", 0.15, 0.11, 0.27, 0.48, 3.25, "Florida Stat. § 718.113 guarantees condo unit owners the right to install EV chargers in assigned spaces."),
    "VA": ("Dominion Energy Virginia", 0.14, 0.10, 0.26, 0.47, 3.18, "Virginia Code § 55.1-1823.1 protects HOA/condo EV charger installations; Dominion EV programs cover apartments."),
    "MN": ("Xcel Energy Minnesota", 0.15, 0.08, 0.27, 0.49, 3.28, "Xcel Energy off-peak EV programs cut charging bills while winter heating increases seasonal kWh/100 mi."),
    "OK": ("PSO / OG&E", 0.12, 0.08, 0.24, 0.45, 2.88, "Cheap Oklahoma electricity makes even public Level 2 attractive, though state EV registration fees add annual overhead."),
    "LA": ("Entergy Louisiana / SWEPCO", 0.12, 0.09, 0.24, 0.46, 2.92, "Low Gulf-Coast utility kWh rates pair with modest gas prices, making public DCFC selection critical for savings."),
    "HI": ("Hawaiian Electric (HECO)", 0.43, 0.28, 0.46, 0.62, 4.68, "Highest US utility kWh rates make Hawaii Time-of-Use daytime/solar windows essential for EV cost savings; HI Stat. § 196-7.5 protects condo EVSE."),
    "AK": ("Chugach Electric / ML&P", 0.24, 0.19, 0.34, 0.54, 4.10, "Cold winter battery preconditioning increases real-world kWh consumption 25%–32% during Anchorage winters."),
    "NJ": ("PSE&G / JCP&L", 0.19, 0.12, 0.31, 0.53, 3.35, "New Jersey P.L. 2020 c.108 grants condo/HOA Right-to-Charge and NJ BPU funds apartment Level 2 installations."),
    "ID": ("Idaho Power", 0.11, 0.09, 0.23, 0.45, 3.55, "Low hydro-heavy Idaho Power rates keep residential charging among the cheapest in the country."),
    "UT": ("Rocky Mountain Power", 0.12, 0.09, 0.24, 0.45, 3.45, "Low Utah electric rates paired with higher Mountain West gas prices amplify per-mile EV savings."),
    "AL": ("Alabama Power / Huntsville Utilities", 0.14, 0.10, 0.25, 0.46, 2.95, "Alabama Power overnight EV discount helps offset Alabama's $200+ annual EV registration fee."),
    "RI": ("Rhode Island Energy", 0.28, 0.20, 0.35, 0.56, 3.45, "High New England electricity makes workplace/free retail L2 valuable for apartment renters."),
    "SC": ("Dominion Energy SC / Duke / Santee Cooper", 0.14, 0.10, 0.25, 0.46, 2.98, "Moderate Southern utility rates require watching South Carolina's biennial EV road-use fee."),
    "AR": ("Entergy Arkansas", 0.12, 0.09, 0.24, 0.45, 2.92, "Low utility kWh rates yield strong per-mile savings when charging on apartment L2 or Level 1."),
    "MS": ("Entergy Mississippi / Mississippi Power", 0.13, 0.10, 0.24, 0.45, 2.88, "Low utility rates help balance Mississippi's EV registration surcharge."),
    "CT": ("Eversource CT / UI", 0.28, 0.19, 0.35, 0.56, 3.48, "Connecticut Right-to-Charge law (SB 4 / CGS 47-68a) protects renters and condo owners requesting L2 chargers."),
    "DE": ("Delmarva Power", 0.16, 0.11, 0.28, 0.50, 3.30, "Delaware requires new residential subdivisions/condos to include EV-ready parking considerations."),
    "NH": ("Eversource NH", 0.25, 0.18, 0.33, 0.55, 3.35, "High New England rates make off-peak TOU plans and membership fast-charge discounts vital."),
    "ME": ("Central Maine Power", 0.26, 0.18, 0.34, 0.55, 3.42, "Maine Efficiency Maine rebates subsidize multifamily property Level 2 installations."),
    "VT": ("Green Mountain Power", 0.21, 0.14, 0.30, 0.52, 3.45, "Green Mountain Power off-peak EV rates and winter cold prep determine annual Vermont driving cost."),
    "ND": ("Xcel Energy ND / Cass County Electric", 0.11, 0.08, 0.23, 0.46, 3.18, "Inexpensive North Dakota power contrasts with severe winter cabin-heating energy draw."),
    "SD": ("Xcel Energy SD / Black Hills Energy", 0.13, 0.09, 0.24, 0.46, 3.15, "Low Plains electric rates offset winter cold consumption spikes."),
    "MT": ("NorthWestern Energy", 0.13, 0.10, 0.24, 0.46, 3.42, "Sparse fast-charging corridors make home/apartment L2 and NACS adapter compatibility high priority."),
    "WY": ("Rocky Mountain Power WY / Black Hills", 0.12, 0.09, 0.24, 0.46, 3.30, "Low Wyoming utility rates help offset Wyoming's $200 annual EV decal fee."),
    "WV": ("Appalachian Power / Mon Power", 0.14, 0.10, 0.25, 0.47, 3.22, "Appalachian elevation grades and state EV fees factor into real-world monthly WV EV budgets."),
    "KS": ("Evergy Kansas", 0.14, 0.09, 0.25, 0.46, 2.98, "Evergy EV off-peak plans keep overnight L2 charging under 4 cents per mile."),
    "IA": ("MidAmerican Energy", 0.13, 0.08, 0.24, 0.46, 3.08, "Wind-rich MidAmerican Energy keeps residential kWh rates among the lowest in the Midwest."),
}

# 150 US Cities across all 50 states + DC: (city, state, stateCode, region, utilityOverrideOrEmpty, resDelta, dcfcDelta)
RAW_CITIES = [
    ("New York", "New York", "NY", "Northeast", "Con Edison", 0.03, 0.03),
    ("Los Angeles", "California", "CA", "West", "LADWP / SoCal Edison", -0.04, -0.02),
    ("Chicago", "Illinois", "IL", "Midwest", "ComEd", 0.00, 0.01),
    ("Houston", "Texas", "TX", "South", "CenterPoint / TXU", 0.00, 0.00),
    ("Phoenix", "Arizona", "AZ", "West", "APS / SRP", 0.00, 0.00),
    ("Philadelphia", "Pennsylvania", "PA", "Northeast", "PECO Energy", 0.01, 0.01),
    ("San Antonio", "Texas", "TX", "South", "CPS Energy", -0.02, -0.02),
    ("San Diego", "California", "CA", "West", "SDG&E", 0.06, 0.02),
    ("Dallas", "Texas", "TX", "South", "Oncor / Reliant", 0.00, 0.00),
    ("San Jose", "California", "CA", "West", "PG&E / San Jose Clean Energy", 0.04, 0.01),
    ("Austin", "Texas", "TX", "South", "Austin Energy", -0.02, -0.02),
    ("Jacksonville", "Florida", "FL", "South", "JEA", -0.02, -0.02),
    ("Fort Worth", "Texas", "TX", "South", "Oncor / TXU", 0.00, 0.00),
    ("Columbus", "Ohio", "OH", "Midwest", "AEP Ohio", 0.00, 0.00),
    ("Charlotte", "North Carolina", "NC", "South", "Duke Energy Carolinas", 0.00, 0.00),
    ("Indianapolis", "Indiana", "IN", "Midwest", "AES Indiana", 0.00, 0.00),
    ("San Francisco", "California", "CA", "West", "PG&E / CleanPowerSF", 0.05, 0.03),
    ("Seattle", "Washington", "WA", "West", "Seattle City Light", -0.01, 0.00),
    ("Denver", "Colorado", "CO", "West", "Xcel Energy", 0.00, 0.00),
    ("Washington", "District of Columbia", "DC", "South", "Pepco DC", 0.00, 0.01),
    ("Boston", "Massachusetts", "MA", "Northeast", "Eversource Boston", 0.01, 0.02),
    ("Nashville", "Tennessee", "TN", "South", "Nashville Electric Service", 0.00, 0.00),
    ("Detroit", "Michigan", "MI", "Midwest", "DTE Energy", 0.00, 0.00),
    ("Portland", "Oregon", "OR", "West", "Portland General Electric", 0.00, 0.00),
    ("Las Vegas", "Nevada", "NV", "West", "NV Energy", 0.00, 0.00),
    ("Memphis", "Tennessee", "TN", "South", "MLGW", -0.01, -0.01),
    ("Louisville", "Kentucky", "KY", "South", "LG&E", 0.00, 0.00),
    ("Baltimore", "Maryland", "MD", "South", "BGE", 0.00, 0.00),
    ("Milwaukee", "Wisconsin", "WI", "Midwest", "We Energies", 0.00, 0.00),
    ("Albuquerque", "New Mexico", "NM", "West", "PNM", 0.00, 0.00),
    ("Tucson", "Arizona", "AZ", "West", "Tucson Electric Power", 0.00, -0.01),
    ("Fresno", "California", "CA", "West", "PG&E", 0.02, -0.01),
    ("Sacramento", "California", "CA", "West", "SMUD", -0.17, -0.06),
    ("Mesa", "Arizona", "AZ", "West", "SRP", -0.01, 0.00),
    ("Kansas City", "Missouri", "MO", "Midwest", "Evergy", 0.00, 0.00),
    ("Atlanta", "Georgia", "GA", "South", "Georgia Power", 0.00, 0.00),
    ("Omaha", "Nebraska", "NE", "Midwest", "OPPD", 0.00, 0.00),
    ("Colorado Springs", "Colorado", "CO", "West", "Colorado Springs Utilities", -0.02, -0.02),
    ("Raleigh", "North Carolina", "NC", "South", "Duke Energy Progress", 0.00, 0.00),
    ("Miami", "Florida", "FL", "South", "Florida Power & Light", 0.00, 0.02),
    ("Virginia Beach", "Virginia", "VA", "South", "Dominion Energy", 0.00, 0.00),
    ("Oakland", "California", "CA", "West", "PG&E / Ava Community Energy", 0.04, 0.01),
    ("Minneapolis", "Minnesota", "MN", "Midwest", "Xcel Energy", 0.00, 0.00),
    ("Tulsa", "Oklahoma", "OK", "South", "PSO", 0.00, 0.00),
    ("Arlington", "Texas", "TX", "South", "Oncor", 0.00, 0.00),
    ("New Orleans", "Louisiana", "LA", "South", "Entergy New Orleans", 0.00, 0.00),
    ("Tampa", "Florida", "FL", "South", "Tampa Electric (TECO)", 0.01, 0.00),
    ("Honolulu", "Hawaii", "HI", "West", "Hawaiian Electric", 0.00, 0.00),
    ("Anaheim", "California", "CA", "West", "Anaheim Public Utilities", -0.10, -0.02),
    ("Aurora", "Colorado", "CO", "West", "Xcel Energy", 0.00, 0.00),
    ("Santa Ana", "California", "CA", "West", "Southern California Edison", 0.00, 0.00),
    ("St. Louis", "Missouri", "MO", "Midwest", "Ameren Missouri", 0.00, 0.00),
    ("Pittsburgh", "Pennsylvania", "PA", "Northeast", "Duquesne Light", 0.00, -0.01),
    ("Corpus Christi", "Texas", "TX", "South", "AEP Texas", 0.00, -0.01),
    ("Riverside", "California", "CA", "West", "Riverside Public Utilities", -0.11, -0.02),
    ("Cincinnati", "Ohio", "OH", "Midwest", "Duke Energy Ohio", 0.00, 0.00),
    ("Lexington", "Kentucky", "KY", "South", "Kentucky Utilities", -0.01, 0.00),
    ("Anchorage", "Alaska", "AK", "West", "Chugach Electric", 0.00, 0.00),
    ("Stockton", "California", "CA", "West", "PG&E", 0.02, -0.01),
    ("St. Paul", "Minnesota", "MN", "Midwest", "Xcel Energy", 0.00, 0.00),
    ("Newark", "New Jersey", "NJ", "Northeast", "PSE&G", 0.00, 0.01),
    ("Greensboro", "North Carolina", "NC", "South", "Duke Energy Carolinas", -0.01, -0.01),
    ("Buffalo", "New York", "NY", "Northeast", "National Grid", -0.05, -0.03),
    ("Plano", "Texas", "TX", "South", "Oncor", 0.00, 0.00),
    ("Lincoln", "Nebraska", "NE", "Midwest", "Lincoln Electric System", -0.01, -0.01),
    ("Orlando", "Florida", "FL", "South", "OUC / Duke Energy FL", 0.00, 0.00),
    ("Irvine", "California", "CA", "West", "Southern California Edison", 0.00, 0.01),
    ("Toledo", "Ohio", "OH", "Midwest", "Toledo Edison", 0.00, -0.01),
    ("Jersey City", "New Jersey", "NJ", "Northeast", "PSE&G", 0.00, 0.02),
    ("Chula Vista", "California", "CA", "West", "SDG&E", 0.05, 0.01),
    ("Durham", "North Carolina", "NC", "South", "Duke Energy", 0.00, 0.00),
    ("Fort Wayne", "Indiana", "IN", "Midwest", "Indiana Michigan Power", -0.01, -0.01),
    ("St. Petersburg", "Florida", "FL", "South", "Duke Energy Florida", 0.01, 0.00),
    ("Laredo", "Texas", "TX", "South", "AEP Texas", -0.01, -0.02),
    ("Madison", "Wisconsin", "WI", "Midwest", "Madison Gas & Electric", 0.01, 0.00),
    ("Chandler", "Arizona", "AZ", "West", "SRP / APS", 0.00, 0.00),
    ("Lubbock", "Texas", "TX", "South", "Lubbock Power & Light", -0.01, -0.02),
    ("Scottsdale", "Arizona", "AZ", "West", "APS", 0.00, 0.01),
    ("Reno", "Nevada", "NV", "West", "NV Energy", 0.00, 0.00),
    ("Baton Rouge", "Louisiana", "LA", "South", "Entergy Louisiana", 0.00, -0.01),
    ("Boise", "Idaho", "ID", "West", "Idaho Power", 0.00, 0.00),
    ("Richmond", "Virginia", "VA", "South", "Dominion Energy", 0.00, 0.00),
    ("Spokane", "Washington", "WA", "West", "Avista Utilities", -0.02, -0.02),
    ("Des Moines", "Iowa", "IA", "Midwest", "MidAmerican Energy", 0.00, 0.00),
    ("Montgomery", "Alabama", "AL", "South", "Alabama Power", 0.00, -0.01),
    ("Tacoma", "Washington", "WA", "West", "Tacoma Power", -0.02, -0.01),
    ("Shreveport", "Louisiana", "LA", "South", "SWEPCO", -0.01, -0.02),
    ("Fremont", "California", "CA", "West", "PG&E", 0.04, 0.01),
    ("Salt Lake City", "Utah", "UT", "West", "Rocky Mountain Power", 0.00, 0.00),
    ("Huntsville", "Alabama", "AL", "South", "Huntsville Utilities", -0.02, -0.02),
    ("Grand Rapids", "Michigan", "MI", "Midwest", "Consumers Energy", 0.00, -0.01),
    ("Knoxville", "Tennessee", "TN", "South", "Knoxville Utilities Board", 0.00, -0.01),
    ("Worcester", "Massachusetts", "MA", "Northeast", "National Grid MA", 0.00, 0.00),
    ("Providence", "Rhode Island", "RI", "Northeast", "Rhode Island Energy", 0.00, 0.00),
    ("Charleston", "South Carolina", "SC", "South", "Dominion Energy SC", 0.00, 0.00),
    ("Savannah", "Georgia", "GA", "South", "Georgia Power", 0.00, -0.01),
    ("Little Rock", "Arkansas", "AR", "South", "Entergy Arkansas", 0.00, 0.00),
    ("Jackson", "Mississippi", "MS", "South", "Entergy Mississippi", 0.00, 0.00),
    ("Hartford", "Connecticut", "CT", "Northeast", "Eversource CT", 0.00, 0.00),
    ("Stamford", "Connecticut", "CT", "Northeast", "Eversource CT", 0.01, 0.02),
    ("New Haven", "Connecticut", "CT", "Northeast", "United Illuminating", 0.00, 0.00),
    ("Albany", "New York", "NY", "Northeast", "National Grid NY", -0.03, -0.02),
    ("Syracuse", "New York", "NY", "Northeast", "National Grid NY", -0.04, -0.03),
    ("Rochester", "New York", "NY", "Northeast", "RG&E", -0.04, -0.03),
    ("Allentown", "Pennsylvania", "PA", "Northeast", "PPL Electric", -0.01, -0.01),
    ("Wilmington", "Delaware", "DE", "South", "Delmarva Power", 0.00, 0.00),
    ("Manchester", "New Hampshire", "NH", "Northeast", "Eversource NH", 0.00, 0.00),
    ("Portland", "Maine", "ME", "Northeast", "Central Maine Power", 0.00, 0.00),
    ("Burlington", "Vermont", "VT", "Northeast", "Burlington Electric", -0.02, -0.02),
    ("Fargo", "North Dakota", "ND", "Midwest", "Xcel Energy ND", 0.00, 0.00),
    ("Sioux Falls", "South Dakota", "SD", "Midwest", "Xcel Energy SD", 0.00, 0.00),
    ("Billings", "Montana", "MT", "West", "NorthWestern Energy", 0.00, 0.00),
    ("Cheyenne", "Wyoming", "WY", "West", "Black Hills Energy", 0.00, 0.00),
    ("Charleston", "West Virginia", "WV", "South", "Appalachian Power", 0.00, 0.00),
    ("Columbia", "South Carolina", "SC", "South", "Dominion Energy SC", 0.00, -0.01),
    ("Birmingham", "Alabama", "AL", "South", "Alabama Power", 0.00, 0.00),
    ("Chattanooga", "Tennessee", "TN", "South", "EPB Chattanooga", 0.00, -0.01),
    ("Wichita", "Kansas", "KS", "Midwest", "Evergy Kansas", 0.00, 0.00),
    ("Fort Lauderdale", "Florida", "FL", "South", "FPL", 0.00, 0.01),
    ("West Palm Beach", "Florida", "FL", "South", "FPL", 0.00, 0.01),
    ("Naples", "Florida", "FL", "South", "FPL", 0.00, 0.01),
    ("Sarasota", "Florida", "FL", "South", "FPL", 0.00, 0.00),
    ("El Paso", "Texas", "TX", "South", "El Paso Electric", -0.01, -0.02),
    ("Frisco", "Texas", "TX", "South", "CoServ / Oncor", 0.00, 0.00),
    ("McKinney", "Texas", "TX", "South", "Oncor / CoServ", 0.00, 0.00),
    ("Tempe", "Arizona", "AZ", "West", "SRP / APS", 0.00, 0.00),
    ("Gilbert", "Arizona", "AZ", "West", "SRP", -0.01, 0.00),
    ("Henderson", "Nevada", "NV", "West", "NV Energy", 0.00, 0.00),
    ("Bellevue", "Washington", "WA", "West", "Puget Sound Energy", 0.01, 0.01),
    ("Redmond", "Washington", "WA", "West", "Puget Sound Energy", 0.01, 0.01),
    ("Naperville", "Illinois", "IL", "Midwest", "Naperville Electric Utility", -0.01, -0.01),
    ("Schaumburg", "Illinois", "IL", "Midwest", "ComEd", 0.00, 0.00),
    ("Reston", "Virginia", "VA", "South", "Dominion Energy", 0.00, 0.01),
    ("Arlington", "Virginia", "VA", "South", "Dominion Energy", 0.00, 0.02),
    ("Bethesda", "Maryland", "MD", "South", "Pepco MD", 0.00, 0.02),
    ("Ann Arbor", "Michigan", "MI", "Midwest", "DTE Energy", 0.00, 0.00),
    ("Boulder", "Colorado", "CO", "West", "Xcel Energy", 0.00, 0.01),
    ("Provo", "Utah", "UT", "West", "Provo City Power", -0.01, -0.01),
    ("Chapel Hill", "North Carolina", "NC", "South", "Duke Energy", 0.00, 0.00),
    ("Bakersfield", "California", "CA", "West", "PG&E", 0.02, -0.01),
    ("Modesto", "California", "CA", "West", "Modesto Irrigation District", -0.14, -0.03),
    ("Boca Raton", "Florida", "FL", "South", "FPL", 0.00, 0.01),
    ("Clearwater", "Florida", "FL", "South", "Duke Energy Florida", 0.01, 0.00),
    ("Pasadena", "California", "CA", "West", "Pasadena Water & Power", -0.08, -0.01),
    ("Santa Monica", "California", "CA", "West", "SoCal Edison / Clean Power Alliance", 0.00, 0.02),
    ("Berkeley", "California", "CA", "West", "PG&E / EBCE", 0.04, 0.01),
    ("Cambridge", "Massachusetts", "MA", "Northeast", "Eversource", 0.01, 0.02),
    ("Alexandria", "Virginia", "VA", "South", "Dominion Energy", 0.00, 0.01),
    ("Plano-Richardson", "Texas", "TX", "South", "Oncor", 0.00, 0.00),
    ("Overland Park", "Kansas", "KS", "Midwest", "Evergy", 0.00, 0.00),
]

# Deduplicate city slugs cleanly if two states share city name (e.g., Portland OR vs Portland ME, Charleston SC vs Charleston WV, Arlington TX vs Arlington VA)
city_counts = {}
for c in RAW_CITIES:
    city_counts[c[0]] = city_counts.get(c[0], 0) + 1

def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")

cities = []
seen_slugs = set()
for city, state, code, region, util_ovr, r_delta, d_delta in RAW_CITIES:
    u_def, res, tou, apt, dcfc, gas, rtc = STATE_PROFILES[code]
    slug_base = f"{city}-{code}" if city_counts[city] > 1 else city
    slug = slugify(slug_base)
    if slug in seen_slugs:
        slug = slugify(f"{city}-{code}")
    seen_slugs.add(slug)

    res_rate = round(max(0.09, res + r_delta), 2)
    tou_rate = round(max(0.06, min(res_rate - 0.02, tou + r_delta * 0.5)), 2)
    apt_rate = round(max(0.18, apt + r_delta * 0.35), 2)
    dcfc_rate = round(max(0.36, dcfc + d_delta), 2)

    climate_note = (
        f"Freezing winters in {city}, {code} add ~22%–28% to EV kWh/100 mi consumption for cabin and pack heating."
        if region in ("Northeast", "Midwest") or code in ("AK", "MT", "WY", "CO", "UT", "ID", "WA")
        else f"Warm summers in {city}, {code} add ~10%–14% cooling load in peak afternoon traffic, while mild winters preserve EPA range."
    )

    cities.append({
        "slug": slug,
        "city": city,
        "state": state,
        "stateCode": code,
        "region": region,
        "utilityName": util_ovr or u_def,
        "residentialRateKwh": res_rate,
        "touOffPeakRateKwh": tou_rate,
        "apartmentL2RateKwh": apt_rate,
        "publicDcfcRateKwh": dcfc_rate,
        "localGasPriceGal": gas,
        "rightToChargeLaw": rtc,
        "climateEfficiencyNote": climate_note,
    })

assert len(cities) == 150, f"Expected 150 cities, got {len(cities)}"
OUT.write_text(json.dumps(cities, indent=2))
print(f"Wrote {len(cities)} cities across {len({c['stateCode'] for c in cities})} states/DC to {OUT}")
