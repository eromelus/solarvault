import os
import csv
import re

inventory_folder = "/Users/sandman/Library/CloudStorage/GoogleDrive-eromelus@gogreenmansolar.com/My Drive/SolarVault/inventory"
csv_filename = "Solar_Master_Inventory.csv"

# Fields to grab from your Obsidian properties
fields = [
    "brand", "model", "watt_min", "watt_max", "weight_lbs", 
    "len_in", "wid_in", "thick_in", "len_mm", "wid_mm", 
    "thick_mm", "cell_type", "voc_min", "voc_max", 
    "isc_min", "isc_max", "cable_length", "frame"
]

def extract_from_obsidian(content):
    data = {}
    # Find the YAML block (between --- lines)
    match = re.search(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL | re.MULTILINE)
    if match:
        yaml_text = match.group(1)
        for field in fields:
            pattern = rf'^{field}:\s*["\']?(.*?)["\']?\s*$'
            val_match = re.search(pattern, yaml_text, re.MULTILINE)
            if val_match:
                val = val_match.group(1)
                # Convert numbers if possible for better sorting in Excel
                try:
                    data[field] = float(val) if "." in val else int(val)
                except:
                    data[field] = val
    return data

all_panels = []

# Scan the folder
if os.path.exists(inventory_folder):
    for filename in sorted(os.listdir(inventory_folder)):
        if filename.endswith(".md"):
            with open(os.path.join(inventory_folder, filename), 'r', encoding='utf-8') as f:
                data = extract_from_obsidian(f.read())
                if data: all_panels.append(data)

# Save to CSV
if all_panels:
    with open(csv_filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(all_panels)
    print(f"✅ Spreadsheet Sync Complete: {len(all_panels)} panels found.")