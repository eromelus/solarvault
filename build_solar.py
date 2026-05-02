import os
import csv
from panel_data import panels  # This pulls the data from your new file

# SET UP PATHS
vault_path = "/Users/sandman/Library/CloudStorage/GoogleDrive-eromelus@gogreenmansolar.com/My Drive/SolarVault/inventory"
csv_filename = "Solar_Master_Inventory.csv"

# CREATE MARKDOWN FILES 
os.makedirs(vault_path, exist_ok=True)

for p in panels:
    safe_model = str(p.get('model')).replace("/", "-").replace(" ", "_")
    filepath = os.path.join(vault_path, f"{p.get('brand')}_{safe_model}.md")
    
    content = f"""---
brand: "{p.get('brand')}"
model: "{p.get('model')}"
watt_min: {p.get('watt_min')}
watt_max: {p.get('watt_max')}
weight_lbs: {p.get('weight_lbs')}
len_in: {p.get('len_in')}
wid_in: {p.get('wid_in')}
thick_in: {p.get('thick_in')}
len_mm: {p.get('len_mm')}
wid_mm: {p.get('wid_mm')}
thick_mm: {p.get('thick_mm')}
cell_type: "{p.get('cell_type')}"
voc_min: {p.get('voc_min')}
voc_max: {p.get('voc_max')}
isc_min: {p.get('isc_min')}
isc_max: {p.get('isc_max')}
cable_length: "{p.get('cable_length')}"
frame: "{p.get('frame')}"
type: datasheet
---
# {p.get('brand')} {p.get('model')}

![[{p.get('pdf_filename')}]]
"""
    with open(filepath, "w") as f:
        f.write(content)

print(f"✅ Created {len(panels)} Obsidian notes.")
