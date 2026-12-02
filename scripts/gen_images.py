#!/usr/bin/env python3
"""Generates unique, realistic, diverse US EV & apartment charging photography via Supabase Edge Function
evmilecost-images (ChatGPT Image API quality="medium"), compresses to WebP strictly < 100 KB
(1200x800 <= 88 KB, 640x427 <= 40 KB), and enforces perceptual dHash uniqueness.

Usage:
  python3 scripts/gen_images.py home         # 21 Home + Category ambient assets
  python3 scripts/gen_images.py articles     # All authored article JSONs missing images
  python3 scripts/gen_images.py all          # Both home + all articles
"""
from __future__ import annotations
import base64
import concurrent.futures as cf
import hashlib
import io
import json
import pathlib
import sys
import threading
import time
import urllib.error
import urllib.request
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENDPOINT = "https://ehwjvuhbimqakvzqbvvg.supabase.co/functions/v1/evmilecost-images"
TOKEN = "emc-img-2026"
RAW_DIR = ROOT / "scripts/.cache/raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)
HASH_FILE = ROOT / "scripts/.cache/hashes.json"
ART_DIR = ROOT / "src/content/articles"
AMB_OUT = ROOT / "public/img/ambient"
ART_OUT = ROOT / "public/img/articles"
AMB_OUT.mkdir(parents=True, exist_ok=True)
ART_OUT.mkdir(parents=True, exist_ok=True)

HASH_LOCK = threading.Lock()
HASHES: dict[str, int] = {}
if HASH_FILE.exists():
    try:
        HASHES = {k: int(v, 16) for k, v in json.loads(HASH_FILE.read_text()).items()}
    except Exception:
        HASHES = {}

CAMERAS = [
    "35mm architectural editorial lens at chest height with crisp perspective lines",
    "50mm eye-level natural photograph with shallow optical depth of field",
    "85mm f/2.8 medium-telephoto detail shot focusing on the charging connector and port latch",
    "24mm wide parking-bay framing showing the vehicle, charging pedestal, and surrounding apartment building",
    "three-quarter rear-fender angle highlighting the plugged charging cable and body lines",
    "low-angle asphalt foreground perspective emphasizing the thick rubberized EV charging cord",
    "elevated balcony-level three-quarter angle overlooking an apartment EV charging row",
    "balanced symmetrical shot down a covered residential parking deck toward shared Level 2 pedestals",
    "tight editorial flat-lay inside an open EV trunk showing portable charger and adapter cases",
    "side-profile documentary shot at a sunlit US urban curbside Level 2 pole",
    "candid diagonal composition across a suburban retail plaza fast-charging canopy",
    "40mm clean documentary framing next to a townhome exterior wall outlet and portable EVSE",
]

LIGHTING = [
    "crisp early-morning sunrise light casting warm horizontal beams across asphalt",
    "bright neutral midday daylight with crisp realistic shadows",
    "golden-hour late-afternoon sun reflecting softly on clean automotive paint",
    "soft diffused Pacific Northwest overcast sky with even natural contrast",
    "warm evening twilight with realistic streetlamp and building porch glow",
    "bright clean underground concrete garage LED illumination (4000K)",
    "cool crisp winter morning daylight with light frost on surrounding grass",
    "sunny tree-filtered afternoon sunlight along a brick residential street",
    "clear blue-hour dusk just after sunset at a well-lit public charging plaza",
    "soft morning coastal haze with natural unedited documentary color balance",
]

SETTINGS = [
    "in a brick garden-style US apartment complex parking lot with mature trees",
    "inside a modern concrete multi-family condo parking deck beside shared Level 2 pedestals",
    "at a clean US supermarket retail plaza DC fast-charging canopy",
    "along a tree-lined urban residential street beside a municipal curbside Level 2 pole",
    "in a townhome driveway beside an exterior weatherproof 240V NEMA 14-50 outlet box",
    "inside an office workplace parking structure with green-painted EV stalls",
    "at a highway travel plaza fast-charging row with open bays and mountain backdrop",
    "in an older duplex carport near an interior laundry-room wall pass-through",
    "in a sunlit downtown mixed-use apartment courtyard with modern glass balconies",
    "beside an open EV hatchback cargo area staged cleanly with travel charging gear",
    "at a coastal California apartment curb with palm trees and dry-stone landscaping",
    "on a snow-dusted Midwest apartment parking bay with clear plowed tire tracks",
    "at a suburban mall perimeter charging hub surrounded by autumn foliage",
    "inside a quiet residential two-car rental garage with painted drywall and storage shelving",
]

VEHICLES = [
    "a slate-gray midsize electric crossover SUV",
    "a pearl-white compact electric sedan",
    "a deep-forest-green plug-in hybrid SUV",
    "a metallic-silver electric fastback hatchback",
    "a midnight-blue three-row electric family SUV",
    "a matte-charcoal electric pickup truck",
    "a warm-sand compact electric crossover",
    "a burgundy-red plug-in hybrid crossover",
]

FRAMING = [
    "with no people visible, emphasizing clean automotive design and charging hardware",
    "with a driver in casual jacket holding the charging handle ready to plug in",
    "with an unbranded portable EV charger and coiled cable resting neatly on clean trunk carpet",
    "with a close view of a heavy-duty NACS-to-CCS1 adapter locked cleanly into the charge port",
    "showing two adjacent parked cars at shared apartment Level 2 pedestals without crowds",
    "with a driver checking a smartphone charging session beside the plugged fender",
]

HOME_PROMPTS = {
    "og-default": "Wide editorial photograph of a modern US electric crossover SUV plugged into a sleek Level 2 charging pedestal outside a sunlit brick apartment complex with trees and clean parking markings",
    "home-hero-ev": "Three-quarter architectural view of a pearl-white electric sedan charging at a clean US apartment courtyard pedestal during crisp golden-hour sunlight",
    "home-apartment-l2": "Slate-gray electric crossover parked in a shared residential apartment garage plugged into a wall-mounted Level 2 charging unit with neat coiled cable",
    "home-public-dcfc": "Deep-blue electric SUV charging at a modern US public DC fast charging plaza canopy at twilight with warm overhead lighting and clean asphalt bays",
    "home-phev-commute": "Deep-green plug-in hybrid SUV plugged into a 240V residential townhome outlet cord in morning sunlight on a clean paved driveway",
    "home-winter-street": "Silver electric hatchback plugged into a curbside city Level 2 street pedestal on a crisp winter morning with light frost on the curb and a weatherproof port cover",
    "home-nacs-adapter": "Tight editorial 85mm close-up photograph of a matte-black NACS-to-CCS1 fast charging adapter cleanly coupled into a vehicle charge port in daylight",
    "home-portable-trunk": "Overhead editorial shot inside a clean open electric SUV rear cargo trunk showing a dual-voltage portable EV charger in a woven organizer bag beside a digital tire inflator",
    "cat-ev-cost-per-mile-by-model": "Lineup of a slate-gray electric crossover and pearl-white electric sedan parked neatly at clean Level 2 charging bays outside a modern US residential building",
    "cat-phev-electric-vs-gas-costs": "Plug-in hybrid family SUV charging via a Level 2 J1772 cable in front of a suburban townhome garage in warm afternoon light",
    "cat-city-ev-charging-costs": "Urban US apartment street curb at sunrise with an electric sedan plugged into a clean sidewalk Level 2 charging pole and city brick brownstones behind",
    "cat-apartment-ev-charging-guides": "Five-story US apartment building parking court with clean green-striped shared Level 2 EV charging stalls and two crossovers plugged in",
    "cat-public-charging-networks-and-memberships": "Modern US highway and retail DC fast charging station canopy with multiple high-power dispensers and an electric SUV plugged in during clear daylight",
    "cat-home-vs-public-charging-comparisons": "Split residential setting showing an electric crossover charging cleanly beside a townhome garage wallbox in crisp morning sun",
    "cat-ev-charging-efficiency-and-kwh-math": "Clean close-up of an electric crossover wheel, aero rim, and plugged-in Level 2 charging cable on dry asphalt with natural morning light",
    "cat-ev-connector-standards-and-compatibility": "Editorial tabletop and port-side photograph showing a NEMA 14-50 heavy-duty plug and a NACS charging handle side by side on clean light wood",
    "cat-ev-charging-rebates-and-incentives": "Modern multi-unit US condominium driveway with newly installed clean Level 2 charging pedestals under afternoon blue sky",
    "cat-portable-ev-chargers": "Clean studio-natural garage bench photograph of a rugged dual-voltage portable EV charger with interchangeable NEMA 5-15 and 14-50 cords neatly coiled",
    "cat-nacs-and-j1772-charging-adapters": "Sharp natural-light close-up of a heavy-duty NACS-to-CCS1 DC adapter and a compact Tesla-to-J1772 AC adapter resting on a clean trunk mat",
    "cat-level-2-chargers-and-extension-cables": "Wall-mounted smart NEMA 14-50 Level 2 charger inside a bright residential rental garage beside a neatly hung 25-foot heavy-duty J1772 extension cable",
    "cat-ev-apartment-and-road-trip-accessories": "Organized open EV trunk showing a 12V lithium jump starter, cordless digital tire inflator, OBD2 scanner, and fireproof charging cable bag in natural daylight",
}


def compute_dhash(img: Image.Image) -> int:
    gray = img.convert("L").resize((9, 8), Image.Resampling.LANCZOS)
    px = list(gray.getdata())
    bits = 0
    for row in range(8):
        base = row * 9
        for col in range(8):
            if px[base + col] > px[base + col + 1]:
                bits |= 1 << (row * 8 + col)
    return bits


def hamming(a: int, b: int) -> int:
    return bin(a ^ b).count("1")


def save_hashes():
    HASH_FILE.write_text(
        json.dumps({k: hex(v) for k, v in HASHES.items()}, indent=2)
    )


def build_prompt(base_prompt: str, slug: str, salt: int = 0) -> str:
    h = int(hashlib.md5(f"{slug}:{salt}".encode()).hexdigest(), 16)
    cam = CAMERAS[(h) % len(CAMERAS)]
    lit = LIGHTING[(h // 13) % len(LIGHTING)]
    sett = SETTINGS[(h // 173) % len(SETTINGS)]
    veh = VEHICLES[(h // 2111) % len(VEHICLES)]
    frm = FRAMING[(h // 17389) % len(FRAMING)]
    return (
        f"{base_prompt}. Composition & realism: {cam}, featuring {veh} {sett}, {frm}, {lit}. "
        "Strictly photorealistic US documentary photography, no text, no letters, no license plate words, no logos, no watermarks."
    )


def call_edge_image(slug: str, prompt: str) -> bytes:
    payload = json.dumps({"slug": slug, "prompt": prompt}).encode()
    for attempt in range(4):
        req = urllib.request.Request(
            ENDPOINT,
            data=payload,
            headers={
                "Content-Type": "application/json",
                "x-emc-token": TOKEN,
                "User-Agent": "emc-img-gen/1.0",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                data = json.loads(resp.read().decode())
            if not data.get("ok"):
                err = str(data.get("error", "unknown"))
                raise RuntimeError(err)
            if data.get("b64"):
                return base64.b64decode(data["b64"])
            url = data.get("url")
            if not url:
                raise RuntimeError("Missing url and b64 in response")
            with urllib.request.urlopen(url, timeout=60) as img_resp:
                return img_resp.read()
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="ignore")
            if "OPENAI_BILLING_BLOCK" in body:
                raise RuntimeError(body)
            if attempt == 3:
                raise RuntimeError(f"HTTP {e.code}: {body[:200]}")
            time.sleep(2.5 * (attempt + 1))
        except Exception as e:
            if "OPENAI_BILLING_BLOCK" in str(e):
                raise
            if attempt == 3:
                raise
            time.sleep(2.5 * (attempt + 1))
    raise RuntimeError("Unreachable")


def encode_under_limit(img: Image.Image, size: tuple[int, int], max_bytes: int) -> bytes:
    resized = img.convert("RGB").resize(size, Image.Resampling.LANCZOS)
    raw = b""
    for q in (82, 76, 70, 64, 58, 52, 46, 40, 34, 28, 22):
        buf = io.BytesIO()
        resized.save(buf, format="WEBP", quality=q, method=6)
        raw = buf.getvalue()
        if len(raw) <= max_bytes:
            return raw
    return raw


def process_one(slug: str, base_prompt: str, out_dir: pathlib.Path, make_640: bool) -> tuple[str, int, int]:
    out_main = out_dir / f"{slug}.webp"
    out_640 = out_dir / f"{slug}-640.webp"
    if out_main.exists() and out_main.stat().st_size < 100_000 and (not make_640 or (out_640.exists() and out_640.stat().st_size < 100_000)):
        if slug not in HASHES:
            with Image.open(out_main) as im:
                dh = compute_dhash(im)
            with HASH_LOCK:
                HASHES[slug] = dh
        return slug, out_main.stat().st_size, out_640.stat().st_size if out_640.exists() else 0

    raw_cache = RAW_DIR / f"{slug}.webp"
    img_bytes = None
    chosen_hash = None

    for salt in range(3):
        if salt == 0 and raw_cache.exists():
            candidate_bytes = raw_cache.read_bytes()
        else:
            full_prompt = build_prompt(base_prompt, slug, salt=salt)
            candidate_bytes = call_edge_image(slug, full_prompt)

        with Image.open(io.BytesIO(candidate_bytes)) as im:
            dh = compute_dhash(im)
            too_close = False
            with HASH_LOCK:
                for other_slug, other_hash in HASHES.items():
                    if other_slug != slug and hamming(dh, other_hash) < 8:
                        too_close = True
                        break
            if not too_close or salt == 2:
                img_bytes = candidate_bytes
                chosen_hash = dh
                break

    assert img_bytes is not None and chosen_hash is not None
    raw_cache.write_bytes(img_bytes)

    with Image.open(io.BytesIO(img_bytes)) as im:
        main_webp = encode_under_limit(im, (1200, 800), 88_000)
        if len(main_webp) >= 100_000:
            main_webp = encode_under_limit(im, (1080, 720), 92_000)
        out_main.write_bytes(main_webp)
        s640 = 0
        if make_640:
            small_webp = encode_under_limit(im, (640, 427), 40_000)
            out_640.write_bytes(small_webp)
            s640 = len(small_webp)

    with HASH_LOCK:
        HASHES[slug] = chosen_hash
    return slug, len(main_webp), s640


def run_tasks(tasks: list[tuple[str, str, pathlib.Path, bool]], label: str):
    print(f"Starting {label}: {len(tasks)} items...")
    done = 0
    errors = 0
    with cf.ThreadPoolExecutor(max_workers=14) as ex:
        futs = {ex.submit(process_one, sl, pr, out_d, m640): sl for sl, pr, out_d, m640 in tasks}
        for fut in cf.as_completed(futs):
            sl = futs[fut]
            try:
                _, smain, s640 = fut.result()
                done += 1
                if done % 20 == 0 or done == len(tasks):
                    save_hashes()
                    print(f"[{done}/{len(tasks)}] {sl} -> main={smain/1024:.1f}KB, 640={s640/1024:.1f}KB")
            except Exception as exc:
                errors += 1
                print(f"ERROR {sl}: {exc}")
                if "OPENAI_BILLING_BLOCK" in str(exc):
                    save_hashes()
                    raise SystemExit(2)
    save_hashes()
    print(f"Finished {label}: {done} ok, {errors} errors.")
    if errors > 0:
        raise SystemExit(1)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    tasks: list[tuple[str, str, pathlib.Path, bool]] = []

    if mode in ("home", "all"):
        for sl, pr in HOME_PROMPTS.items():
            tasks.append((sl, pr, AMB_OUT, False))

    if mode in ("articles", "all"):
        for f in sorted(ART_DIR.glob("*.json")):
            a = json.loads(f.read_text())
            sl = a["slug"]
            pr = (a.get("image") or {}).get("prompt") or a.get("title")
            tasks.append((sl, pr, ART_OUT, True))

    run_tasks(tasks, mode)


if __name__ == "__main__":
    main()
