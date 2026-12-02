#!/usr/bin/env python3
"""Generates src/data/vehicles.json with 85 popular US EV & PHEV models (70 BEVs + 15 PHEVs)."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "src/data/vehicles.json"

# BEV tuple: (slug, name, make, model, bodyStyle, usableKwh, epaMiPerKwh, nativePort, superchargerAccess, maxAcKw, maxDcKw)
BEVS = [
    ("tesla-model-y-long-range", "Tesla Model Y Long Range AWD", "Tesla", "Model Y", "Compact SUV", 75.0, 3.6, "NACS", "native", 11.5, 250),
    ("tesla-model-y-rwd", "Tesla Model Y RWD", "Tesla", "Model Y", "Compact SUV", 60.0, 3.8, "NACS", "native", 11.5, 175),
    ("tesla-model-3-long-range", "Tesla Model 3 Long Range AWD", "Tesla", "Model 3", "Sedan", 75.0, 4.1, "NACS", "native", 11.5, 250),
    ("tesla-model-3-rwd", "Tesla Model 3 RWD", "Tesla", "Model 3", "Sedan", 57.5, 4.3, "NACS", "native", 7.6, 170),
    ("tesla-model-s-awd", "Tesla Model S AWD", "Tesla", "Model S", "Luxury Sedan", 95.0, 3.6, "NACS", "native", 11.5, 250),
    ("tesla-model-x-awd", "Tesla Model X AWD", "Tesla", "Model X", "Luxury SUV", 95.0, 3.1, "NACS", "native", 11.5, 250),
    ("tesla-cybertruck-awd", "Tesla Cybertruck AWD", "Tesla", "Cybertruck", "Pickup Truck", 123.0, 2.4, "NACS", "native", 11.5, 325),
    ("chevy-equinox-ev-fwd", "Chevrolet Equinox EV FWD", "Chevrolet", "Equinox EV", "Compact SUV", 85.0, 3.4, "CCS1", "adapter", 11.5, 150),
    ("chevy-equinox-ev-awd", "Chevrolet Equinox EV AWD", "Chevrolet", "Equinox EV", "Compact SUV", 85.0, 3.1, "CCS1", "adapter", 11.5, 150),
    ("chevy-blazer-ev-awd", "Chevrolet Blazer EV AWD", "Chevrolet", "Blazer EV", "Midsize SUV", 85.0, 3.0, "CCS1", "adapter", 11.5, 150),
    ("chevy-blazer-ev-rwd", "Chevrolet Blazer EV RS RWD", "Chevrolet", "Blazer EV", "Midsize SUV", 102.0, 3.0, "CCS1", "adapter", 11.5, 190),
    ("chevy-bolt-ev", "Chevrolet Bolt EV", "Chevrolet", "Bolt EV", "Hatchback", 65.0, 3.8, "CCS1", "adapter", 11.5, 55),
    ("chevy-bolt-euv", "Chevrolet Bolt EUV", "Chevrolet", "Bolt EUV", "Compact Crossover", 65.0, 3.5, "CCS1", "adapter", 11.5, 55),
    ("chevy-silverado-ev-rst", "Chevrolet Silverado EV RST", "Chevrolet", "Silverado EV", "Pickup Truck", 200.0, 2.1, "CCS1", "adapter", 19.2, 350),
    ("gmc-sierra-ev-denali", "GMC Sierra EV Denali", "GMC", "Sierra EV", "Pickup Truck", 200.0, 2.1, "CCS1", "adapter", 19.2, 350),
    ("gmc-hummer-ev-suv", "GMC Hummer EV SUV", "GMC", "Hummer EV", "Full-Size SUV", 170.0, 1.6, "CCS1", "adapter", 19.2, 300),
    ("cadillac-lyriq-awd", "Cadillac Lyriq AWD", "Cadillac", "Lyriq", "Luxury SUV", 102.0, 2.9, "CCS1", "adapter", 11.5, 190),
    ("cadillac-optiq-awd", "Cadillac Optiq AWD", "Cadillac", "Optiq", "Luxury Compact SUV", 85.0, 3.2, "CCS1", "adapter", 11.5, 150),
    ("ford-mustang-mach-e-ext", "Ford Mustang Mach-E Extended Range", "Ford", "Mustang Mach-E", "Compact SUV", 91.0, 3.1, "CCS1", "adapter", 11.5, 150),
    ("ford-mustang-mach-e-std", "Ford Mustang Mach-E Standard Range", "Ford", "Mustang Mach-E", "Compact SUV", 72.0, 3.2, "CCS1", "adapter", 11.5, 115),
    ("ford-f150-lightning-er", "Ford F-150 Lightning Extended Range", "Ford", "F-150 Lightning", "Pickup Truck", 131.0, 2.2, "CCS1", "adapter", 19.2, 180),
    ("ford-f150-lightning-sr", "Ford F-150 Lightning Standard Range", "Ford", "F-150 Lightning", "Pickup Truck", 98.0, 2.3, "CCS1", "adapter", 11.5, 150),
    ("hyundai-ioniq-5-lr-rwd", "Hyundai Ioniq 5 Long Range RWD", "Hyundai", "Ioniq 5", "Compact SUV", 84.0, 3.5, "NACS", "native", 11.0, 240),
    ("hyundai-ioniq-5-awd", "Hyundai Ioniq 5 AWD", "Hyundai", "Ioniq 5", "Compact SUV", 77.4, 3.1, "CCS1", "adapter", 11.0, 235),
    ("hyundai-ioniq-6-rwd", "Hyundai Ioniq 6 Long Range RWD", "Hyundai", "Ioniq 6", "Sedan", 77.4, 4.2, "CCS1", "adapter", 11.0, 235),
    ("hyundai-kona-electric", "Hyundai Kona Electric Long Range", "Hyundai", "Kona Electric", "Subcompact SUV", 64.8, 3.7, "CCS1", "adapter", 11.0, 100),
    ("kia-ev6-wind-rwd", "Kia EV6 Long Range RWD", "Kia", "EV6", "Crossover", 77.4, 3.5, "CCS1", "adapter", 11.0, 235),
    ("kia-ev6-awd", "Kia EV6 GT-Line AWD", "Kia", "EV6", "Crossover", 77.4, 3.1, "CCS1", "adapter", 11.0, 235),
    ("kia-ev9-light-lr", "Kia EV9 Light Long Range", "Kia", "EV9", "3-Row SUV", 99.8, 2.8, "CCS1", "adapter", 11.0, 210),
    ("kia-ev9-gt-line", "Kia EV9 GT-Line AWD", "Kia", "EV9", "3-Row SUV", 99.8, 2.5, "CCS1", "adapter", 11.0, 210),
    ("kia-niro-ev", "Kia Niro EV", "Kia", "Niro EV", "Compact Crossover", 64.8, 3.6, "CCS1", "adapter", 11.0, 85),
    ("genesis-gv60-awd", "Genesis GV60 Advanced AWD", "Genesis", "GV60", "Luxury Crossover", 77.4, 3.0, "CCS1", "adapter", 11.0, 235),
    ("genesis-electrified-gv70", "Genesis Electrified GV70", "Genesis", "Electrified GV70", "Luxury SUV", 77.4, 2.8, "CCS1", "adapter", 11.0, 235),
    ("rivian-r1s-dual-large", "Rivian R1S Dual Large Pack", "Rivian", "R1S", "3-Row SUV", 109.4, 2.5, "CCS1", "adapter", 11.5, 210),
    ("rivian-r1s-max-pack", "Rivian R1S Dual Max Pack", "Rivian", "R1S", "3-Row SUV", 141.5, 2.5, "CCS1", "adapter", 11.5, 220),
    ("rivian-r1t-dual-large", "Rivian R1T Dual Large Pack", "Rivian", "R1T", "Pickup Truck", 109.4, 2.5, "CCS1", "adapter", 11.5, 210),
    ("honda-prologue-awd", "Honda Prologue EX/Touring AWD", "Honda", "Prologue", "Midsize SUV", 85.0, 3.0, "CCS1", "adapter", 11.5, 150),
    ("honda-prologue-fwd", "Honda Prologue EX FWD", "Honda", "Prologue", "Midsize SUV", 85.0, 3.2, "CCS1", "adapter", 11.5, 150),
    ("acura-zdx-awd", "Acura ZDX A-Spec AWD", "Acura", "ZDX", "Luxury SUV", 102.0, 2.8, "CCS1", "adapter", 11.5, 190),
    ("volkswagen-id4-pro-rwd", "Volkswagen ID.4 Pro RWD", "Volkswagen", "ID.4", "Compact SUV", 77.0, 3.4, "CCS1", "adapter", 11.0, 175),
    ("volkswagen-id4-pro-s-awd", "Volkswagen ID.4 Pro S AWD", "Volkswagen", "ID.4", "Compact SUV", 77.0, 3.1, "CCS1", "adapter", 11.0, 175),
    ("volkswagen-id-buzz", "Volkswagen ID. Buzz", "Volkswagen", "ID. Buzz", "Electric Van", 86.0, 2.4, "CCS1", "adapter", 11.0, 200),
    ("nissan-ariya-engage-fwd", "Nissan Ariya Engage FWD", "Nissan", "Ariya", "Compact SUV", 63.0, 3.2, "CCS1", "adapter", 7.2, 130),
    ("nissan-ariya-evolve-lr", "Nissan Ariya Venture+/Evolve+ 87 kWh", "Nissan", "Ariya", "Compact SUV", 87.0, 3.1, "CCS1", "adapter", 7.2, 130),
    ("nissan-leaf-sv-plus", "Nissan Leaf SV Plus", "Nissan", "Leaf", "Hatchback", 60.0, 3.4, "J1772", "destination-only", 6.6, 100),
    ("toyota-bz4x-fwd", "Toyota bZ4X XLE FWD", "Toyota", "bZ4X", "Compact SUV", 63.4, 3.5, "CCS1", "destination-only", 7.6, 150),
    ("subaru-solterra-awd", "Subaru Solterra AWD", "Subaru", "Solterra", "Compact SUV", 63.4, 3.1, "CCS1", "destination-only", 7.6, 100),
    ("lexus-rz-450e", "Lexus RZ 450e AWD", "Lexus", "RZ 450e", "Luxury SUV", 63.4, 3.0, "CCS1", "destination-only", 7.6, 150),
    ("bmw-i4-edrive40", "BMW i4 eDrive40", "BMW", "i4", "Luxury Sedan", 81.5, 3.5, "CCS1", "adapter", 11.0, 205),
    ("bmw-i5-edrive40", "BMW i5 eDrive40", "BMW", "i5", "Executive Sedan", 81.2, 3.3, "CCS1", "adapter", 11.0, 205),
    ("bmw-ix-xdrive50", "BMW iX xDrive50", "BMW", "iX", "Luxury SUV", 105.2, 2.8, "CCS1", "adapter", 11.0, 195),
    ("mercedes-eqb-300", "Mercedes-Benz EQB 300 4MATIC", "Mercedes-Benz", "EQB", "Compact Luxury SUV", 70.5, 2.8, "CCS1", "adapter", 9.6, 100),
    ("mercedes-eqe-350-suv", "Mercedes-Benz EQE 350+ SUV", "Mercedes-Benz", "EQE SUV", "Luxury SUV", 90.6, 2.9, "CCS1", "adapter", 9.6, 170),
    ("mercedes-eqs-450-sedan", "Mercedes-Benz EQS 450+ Sedan", "Mercedes-Benz", "EQS", "Flagship Sedan", 108.4, 3.2, "CCS1", "adapter", 9.6, 200),
    ("audi-q4-e-tron-55", "Audi Q4 e-tron 55 Quattro", "Audi", "Q4 e-tron", "Luxury Compact SUV", 77.0, 3.0, "CCS1", "destination-only", 11.0, 175),
    ("audi-q8-e-tron", "Audi Q8 e-tron Quattro", "Audi", "Q8 e-tron", "Luxury SUV", 106.0, 2.5, "CCS1", "destination-only", 9.6, 170),
    ("porsche-taycan-rwd", "Porsche Taycan RWD (Performance Battery Plus)", "Porsche", "Taycan", "Sports Sedan", 97.0, 3.0, "CCS1", "destination-only", 11.0, 320),
    ("porsche-macan-ev", "Porsche Macan Electric 4", "Porsche", "Macan EV", "Luxury SUV", 95.0, 2.9, "CCS1", "destination-only", 11.0, 270),
    ("volvo-ex30-twin", "Volvo EX30 Twin Motor", "Volvo", "EX30", "Subcompact SUV", 64.0, 3.4, "CCS1", "adapter", 11.0, 153),
    ("volvo-xc40-recharge", "Volvo EX40 / XC40 Recharge", "Volvo", "EX40", "Compact SUV", 79.0, 3.0, "CCS1", "adapter", 11.0, 200),
    ("polestar-2-lr-rwd", "Polestar 2 Long Range Single Motor", "Polestar", "Polestar 2", "Fastback Sedan", 79.0, 3.7, "CCS1", "adapter", 11.0, 205),
    ("polestar-3-lr-awd", "Polestar 3 Long Range Dual Motor", "Polestar", "Polestar 3", "Luxury SUV", 107.0, 2.7, "CCS1", "adapter", 11.0, 250),
    ("lucid-air-pure", "Lucid Air Pure RWD", "Lucid", "Air", "Luxury Sedan", 84.0, 4.4, "CCS1", "adapter", 19.2, 250),
    ("lucid-air-touring", "Lucid Air Touring AWD", "Lucid", "Air", "Luxury Sedan", 92.0, 4.0, "CCS1", "adapter", 19.2, 250),
    ("fiat-500e-us", "Fiat 500e", "Fiat", "500e", "City Hatchback", 37.3, 3.9, "CCS1", "destination-only", 11.0, 85),
    ("mini-cooper-se", "MINI Cooper Electric SE", "MINI", "Cooper SE", "City Hatchback", 28.9, 3.6, "CCS1", "destination-only", 7.4, 50),
    ("mini-countryman-se", "MINI Countryman SE ALL4", "MINI", "Countryman SE", "Compact SUV", 64.6, 3.1, "CCS1", "destination-only", 11.0, 130),
    ("dodge-charger-daytona-ev", "Dodge Charger Daytona R/T", "Dodge", "Charger Daytona", "Muscle Coupe", 93.9, 2.7, "CCS1", "destination-only", 11.0, 183),
    ("jeep-wagoneer-s", "Jeep Wagoneer S", "Jeep", "Wagoneer S", "Midsize SUV", 93.9, 2.8, "CCS1", "destination-only", 11.0, 200),
    ("vinfast-vf8-plus", "VinFast VF 8 Eco/Plus", "VinFast", "VF 8", "Midsize SUV", 87.7, 2.7, "CCS1", "destination-only", 11.0, 150),
]

# PHEV tuple: (slug, name, make, model, bodyStyle, usableKwh, epaMiPerKwh, phevElectricRangeMi, phevHybridMpg, maxAcKw)
PHEVS = [
    ("toyota-rav4-prime", "Toyota RAV4 Prime PHEV", "Toyota", "RAV4 Prime", "Compact SUV", 14.5, 2.9, 42, 38, 6.6),
    ("toyota-prius-prime", "Toyota Prius Prime PHEV", "Toyota", "Prius Prime", "Hatchback", 10.9, 4.0, 44, 52, 3.3),
    ("jeep-wrangler-4xe", "Jeep Wrangler 4xe PHEV", "Jeep", "Wrangler 4xe", "Off-Road SUV", 14.8, 1.5, 21, 20, 7.2),
    ("jeep-grand-cherokee-4xe", "Jeep Grand Cherokee 4xe", "Jeep", "Grand Cherokee 4xe", "Midsize SUV", 14.8, 1.7, 25, 23, 7.2),
    ("chrysler-pacifica-hybrid", "Chrysler Pacifica Plug-In Hybrid", "Chrysler", "Pacifica Hybrid", "Minivan", 13.8, 2.4, 32, 30, 6.6),
    ("kia-sportage-phev", "Kia Sportage Plug-In Hybrid", "Kia", "Sportage PHEV", "Compact SUV", 11.6, 2.9, 34, 35, 7.2),
    ("kia-niro-phev", "Kia Niro Plug-In Hybrid", "Kia", "Niro PHEV", "Compact Crossover", 9.6, 3.4, 33, 48, 3.3),
    ("kia-sorento-phev", "Kia Sorento Plug-In Hybrid", "Kia", "Sorento PHEV", "3-Row SUV", 12.0, 2.5, 30, 34, 3.3),
    ("hyundai-tucson-phev", "Hyundai Tucson Plug-In Hybrid", "Hyundai", "Tucson PHEV", "Compact SUV", 11.6, 2.8, 33, 35, 7.2),
    ("ford-escape-phev", "Ford Escape Plug-In Hybrid", "Ford", "Escape PHEV", "Compact SUV", 11.2, 3.3, 37, 40, 3.3),
    ("mazda-cx90-phev", "Mazda CX-90 Plug-In Hybrid", "Mazda", "CX-90 PHEV", "3-Row SUV", 14.5, 1.8, 26, 25, 7.2),
    ("volvo-xc60-recharge", "Volvo XC60 Recharge PHEV", "Volvo", "XC60 Recharge", "Luxury SUV", 14.9, 2.3, 35, 28, 3.6),
    ("volvo-xc90-recharge", "Volvo XC90 Recharge PHEV", "Volvo", "XC90 Recharge", "Luxury 3-Row SUV", 14.9, 2.1, 32, 27, 3.6),
    ("bmw-x5-xdrive50e", "BMW X5 xDrive50e PHEV", "BMW", "X5 xDrive50e", "Luxury SUV", 25.7, 1.6, 39, 22, 7.4),
    ("mitsubishi-outlander-phev", "Mitsubishi Outlander PHEV", "Mitsubishi", "Outlander PHEV", "3-Row SUV", 16.5, 2.3, 38, 26, 3.5),
]

def compat_for_bev(port: str, sc: str) -> list[str]:
    if port == "NACS":
        return [
            "lectron-level-1-2-portable-nacs",
            "j1772-to-nacs-lock-combo",
            "tesla-ccs1-to-nacs-adapter",
            "noco-boost-gb40-jump-starter",
            "fanttik-x8-apex-tire-inflator",
        ]
    if sc == "adapter":
        return [
            "lectron-level-1-2-portable-j1772-40a",
            "lectron-vortex-nacs-to-ccs1",
            "lectron-tesla-to-j1772-48a",
            "ev-j1772-extension-cable-20ft",
            "fanttik-x8-apex-tire-inflator",
        ]
    return [
        "lectron-level-1-2-portable-j1772-40a",
        "lectron-tesla-to-j1772-48a",
        "ev-j1772-extension-cable-20ft",
        "noco-boost-gb40-jump-starter",
        "fanttik-x8-apex-tire-inflator",
    ]

vehicles = []
for slug, name, make, model, body, kwh, mp_kwh, port, sc, ac_kw, dc_kw in BEVS:
    vehicles.append({
        "slug": slug,
        "name": name,
        "make": make,
        "model": model,
        "bodyStyle": body,
        "powertrain": "BEV",
        "usableKwh": kwh,
        "epaMiPerKwh": mp_kwh,
        "kwhPer100Mi": round(100.0 / mp_kwh, 1),
        "nativePort": port,
        "superchargerAccess": sc,
        "maxAcKw": ac_kw,
        "maxDcKw": dc_kw,
        "charge20To80Kwh": round(kwh * 0.60, 1),
        "phevElectricRangeMi": None,
        "phevHybridMpg": None,
        "compatibleProductIds": compat_for_bev(port, sc),
    })

for slug, name, make, model, body, kwh, mp_kwh, erange, mpg, ac_kw in PHEVS:
    vehicles.append({
        "slug": slug,
        "name": name,
        "make": make,
        "model": model,
        "bodyStyle": body,
        "powertrain": "PHEV",
        "usableKwh": kwh,
        "epaMiPerKwh": mp_kwh,
        "kwhPer100Mi": round(100.0 / mp_kwh, 1),
        "nativePort": "J1772",
        "superchargerAccess": "destination-only",
        "maxAcKw": ac_kw,
        "maxDcKw": 0,
        "charge20To80Kwh": round(kwh * 0.85, 1),
        "phevElectricRangeMi": erange,
        "phevHybridMpg": mpg,
        "compatibleProductIds": [
            "schumacher-sc1455-level1-2",
            "lectron-15a-level1-j1772-budget",
            "lectron-tesla-to-j1772-48a",
            "ev-j1772-extension-cable-20ft",
            "noco-boost-gb40-jump-starter",
        ],
    })

OUT.write_text(json.dumps(vehicles, indent=2))
print(f"Wrote {len(vehicles)} vehicles ({len(BEVS)} BEVs + {len(PHEVS)} PHEVs) to {OUT}")
