import csv
import re
from pathlib import Path

WAREHOUSE_FILE = Path(__file__).parent / "Inventory in Warehouse.csv"
MASTER_FILE = Path(__file__).parent / "Solar_Master_Inventory.csv"
OUTPUT_FILE = Path(__file__).parent / "Merged_Inventory.csv"

# Ordered longest-first so "SILFAB" matches before "SIL", etc.
BRAND_PREFIXES = [
    ("JASOLAR", "JA Solar"),
    ("SUNPOWER", "SunPower"),
    ("SUNTECH", "Suntech"),
    ("SUNIVA", "Suniva"),
    ("SILFAB", "Silfab"),
    ("RUNERGY", None),
    ("APLSOL", None),
    ("SOLARCTY", None),
    ("SOLAREV", None),
    ("WAREE", "Waaree"),
    ("MISS", "Mission Solar"),
    ("QCELL", "Q CELLS"),
    ("QPEAK", "Q CELLS"),
    ("QPLUS", "Q CELLS"),
    ("QPRO", "Q CELLS"),
    ("JASOL", "JA Solar"),
    ("JINK", "Jinko Solar"),
    ("TRINA", "Trina"),
    ("SILF", "Silfab"),
    ("HEL", "Heliene"),
    ("CAN", "Canadian Solar"),
    ("LON", "LONGi"),
    ("REC", "REC"),
    ("LG", "LG"),
    ("HIS", "Hyundai"),
    ("HIP", "Sanyo"),
    ("JKM", "Jinko Solar"),
    ("JAM", "JA Solar"),
    ("JAP", "JA Solar"),
    ("TSM", "Trina"),
    ("SLG", "Silfab"),
    ("SIL", "Silfab"),
    ("STP", "Suntech"),
    ("STE", "Suntech"),
    ("VSUN", "VSUN"),
    ("MSE", "Mission Solar"),
    ("BVM", "Boviet Solar"),
    ("CS", "Canadian Solar"),
    ("GCL", "GCL"),
    ("DNA", "Aptos Solar Technology"),
    ("MPE", "Schuco"),
    ("VBHN", "Panasonic"),
    ("KU", "Kyocera"),
    ("YL", "Yingli"),
    ("CT", "CertainTeed"),
    ("SC", "Tesla-SolarCity"),
    ("JW", "Jolywood"),
    ("ND", "Sharp"),
    ("HT", None),
    ("PM", "Conergy"),
    ("XT", "Solaria"),
]

SPECIAL_ITEMS = {
    "365R-PD": "Solaria",
    "XT- 365R-PD": "Solaria",
}

SPEC_COLS = [
    "brand", "model", "watt_min", "watt_max", "weight_lbs",
    "len_in", "wid_in", "thick_in", "len_mm", "wid_mm", "thick_mm",
    "cell_type", "voc_min", "voc_max", "isc_min", "isc_max", "cable_length",
]

OUTPUT_COLS = [
    "warehouse", "item_no", "item_description", "bin_location",
    "in_stock", "available", "match_status",
] + SPEC_COLS


def load_master(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("brand"):
                rows.append(row)
    return rows


def parse_warehouse(path):
    items = []
    current_warehouse = ""
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        for row in reader:
            if not any(row):
                continue
            # Warehouse header row: "Whse:,FL,..."
            if row[0].strip() == "Whse:":
                current_warehouse = row[1].strip()
                continue
            # Skip column header row
            if row[0].strip() == "Item No.":
                continue
            # Skip total / grand total rows
            if not row[0].strip() or "Total" in (row[6] or ""):
                continue
            item_no = row[0].strip()
            desc = row[1].strip()
            bin_loc = row[3].strip()
            in_stock = row[4].strip()
            available = row[5].strip()
            items.append({
                "warehouse": current_warehouse,
                "item_no": item_no,
                "item_description": desc,
                "bin_location": bin_loc,
                "in_stock": in_stock,
                "available": available,
            })
    return items


def resolve_brand(item_no, _desc):
    key = item_no.upper()
    # Strip leading "U-" re-seller prefix
    if key.startswith("U-"):
        key = key[2:]
    for prefix, brand in SPECIAL_ITEMS.items():
        if key == prefix.upper():
            return brand
    for prefix, brand in BRAND_PREFIXES:
        if key.startswith(prefix):
            return brand
    return None


def extract_wattage(item_no, desc):
    # Try description first for explicit watt mentions
    m = re.search(r'\b(\d{3,4})\s*W', desc, re.IGNORECASE)
    if m:
        return int(m.group(1))
    # Item number: last group of 3-4 digits (possibly after a dot)
    candidates = re.findall(r'[\.\-]?(\d{3,4})(?:[A-Za-z]*)?$', item_no)
    if candidates:
        val = int(candidates[-1])
        if 100 <= val <= 900:
            return val
    # Any 3-4 digit number in item_no
    all_nums = re.findall(r'(\d{3,4})', item_no)
    for n in reversed(all_nums):
        val = int(n)
        if 100 <= val <= 900:
            return val
    return None


def match_exact(item_no, desc, master):
    item_upper = item_no.upper()
    desc_upper = desc.upper()
    for row in master:
        model_upper = row["model"].upper()
        if model_upper and (model_upper in item_upper or item_upper in model_upper):
            return row, "EXACT"
        if model_upper and model_upper in desc_upper:
            return row, "EXACT"
    return None, None


def match_brand_watt(brand, wattage, master, tolerance=5):
    if not brand or wattage is None:
        return None, None
    candidates = []
    for row in master:
        if row["brand"].lower() != brand.lower():
            continue
        try:
            wmin = float(row["watt_min"])
            wmax = float(row["watt_max"])
        except (ValueError, TypeError):
            continue
        if (wmin - tolerance) <= wattage <= (wmax + tolerance):
            candidates.append(row)
    if len(candidates) == 1:
        return candidates[0], "BRAND+WATT"
    if len(candidates) > 1:
        best = min(candidates, key=lambda r: abs((float(r["watt_min"]) + float(r["watt_max"])) / 2 - wattage))
        return best, "BRAND+WATT"
    return None, None


def match_description(brand, desc, master):
    desc_upper = desc.upper()
    for row in master:
        if brand and row["brand"].lower() != brand.lower():
            continue
        model_upper = row["model"].upper()
        # Check if significant tokens from model appear in description
        tokens = re.findall(r'[A-Z0-9]{3,}', model_upper)
        if tokens and all(t in desc_upper for t in tokens[:2]):
            return row, "DESCRIPTION"
    return None, None


def merge():
    master = load_master(MASTER_FILE)
    items = parse_warehouse(WAREHOUSE_FILE)

    results = []
    stats = {"EXACT": 0, "BRAND+WATT": 0, "DESCRIPTION": 0, "UNMATCHED": 0}

    for item in items:
        item_no = item["item_no"]
        desc = item["item_description"]

        brand = resolve_brand(item_no, None)
        wattage = extract_wattage(item_no, desc)

        matched_row, status = match_exact(item_no, desc, master)

        if not matched_row:
            matched_row, status = match_brand_watt(brand, wattage, master)

        if not matched_row:
            matched_row, status = match_description(brand, desc, master)

        if not matched_row:
            status = "UNMATCHED"

        stats[status] += 1

        out = {
            "warehouse": item["warehouse"],
            "item_no": item_no,
            "item_description": desc,
            "bin_location": item["bin_location"],
            "in_stock": item["in_stock"],
            "available": item["available"],
            "match_status": status,
        }
        for col in SPEC_COLS:
            out[col] = matched_row[col] if matched_row else ""

        results.append(out)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLS)
        writer.writeheader()
        writer.writerows(results)

    print(f"Wrote {len(results)} rows to {OUTPUT_FILE.name}")
    print(f"  EXACT:       {stats['EXACT']}")
    print(f"  BRAND+WATT:  {stats['BRAND+WATT']}")
    print(f"  DESCRIPTION: {stats['DESCRIPTION']}")
    print(f"  UNMATCHED:   {stats['UNMATCHED']}")

    unmatched = [r for r in results if r["match_status"] == "UNMATCHED"]
    if unmatched:
        print("\nUnmatched items:")
        for r in unmatched:
            print(f"  [{r['warehouse']}] {r['item_no']} — {r['item_description']}")


if __name__ == "__main__":
    merge()
