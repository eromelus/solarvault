panels = [
 
    # ── VSUN_VSUN380-72MH-VSUN360-72MH_360-380W.pdf ──────────────────────────
    # Monocrystalline, 72-cell (6×12), 156.75×156.75 mm cells.
    # Covers VSUN360/365/370/375/380-72MH (360–380 W).
    # Cable: 1200 mm, 4 mm², MC4-compatible.
    # Frame: Anodized aluminum profile.
    {
        "brand": "VSUN",
        "model": "VSUN360~380-72MH",
        "watt_min": 360,
        "watt_max": 380,
        "weight_lbs": round(22.0 * 2.20462, 2),       # 22.0 kg × 2.20462
        "len_in": round(1956 / 25.4, 2),
        "wid_in": round(990 / 25.4, 2),
        "thick_in": round(40 / 25.4, 2),
        "len_mm": 1956,
        "wid_mm": 990,
        "thick_mm": 40,
        "cell_type": "Monocrystalline",
        "voc_min": 47.3,
        "voc_max": 47.8,
        "isc_min": 9.67,
        "isc_max": 10.07,
        "cable_length": 1200,
        "frame": "Anodized Aluminum",
        "pdf_filename": "VSUN_VSUN380-72MH-VSUN360-72MH_360-380W.pdf",
    },
 
    # ── Yingli_Poly_210-235W.pdf ──────────────────────────────────────────────
    # Polycrystalline (multicrystalline), 60-cell (156×156 mm).
    # Covers YL210~235P-29b (210–235 W); +/-3% power tolerance.
    # Cable: "1,200 (900) mm" — Yingli notation for positive 1200 mm / negative 900 mm.
    # Using positive lead = 1200 mm.
    # Frame: robust anodized aluminum alloy.
    {
        "brand": "Yingli",
        "model": "YL210~235P-29b",
        "watt_min": 210,
        "watt_max": 235,
        "weight_lbs": round(19.8 * 2.20462, 2),       # 19.8 kg × 2.20462
        "len_in": round(1650 / 25.4, 2),
        "wid_in": round(990 / 25.4, 2),
        "thick_in": round(50 / 25.4, 2),
        "len_mm": 1650,
        "wid_mm": 990,
        "thick_mm": 50,
        "cell_type": "Multicrystalline",
        "voc_min": 36.0,
        "voc_max": 37.0,
        "isc_min": 7.95,
        "isc_max": 8.54,
        "cable_length": 1200,                          # positive lead; negative is 900 mm
        "frame": "Anodized Aluminum",
        "pdf_filename": "Yingli_Poly_210-235W.pdf",
    },
 
    # ── Yingli_YGE-245_245W.pdf ───────────────────────────────────────────────
    # Polysilicon multicrystalline, 60-cell (156×156 mm).
    # YGE245 Series: YL230~245P-29b (230–245 W); -0/+5 W tolerance.
    # Dimensions and weight stated directly in US units.
    # Cable: 43.31 in (1100 mm), 12 AWG PV Wire.
    # Frame: Aluminum alloy / anodized silver or black → "Anodized Aluminum".
    {
        "brand": "Yingli",
        "model": "YGE245 Series (YL230~245P-29b)",
        "watt_min": 230,
        "watt_max": 245,
        "weight_lbs": 42.1,                           # stated as 42.1 lbs (19.1 kg)
        "len_in": 64.96,                              # stated as 64.96 in (1650 mm)
        "wid_in": 38.98,                              # stated as 38.98 in (990 mm)
        "thick_in": 1.57,                             # stated as 1.57 in (40 mm)
        "len_mm": 1650,
        "wid_mm": 990,
        "thick_mm": 40,
        "cell_type": "Multicrystalline",
        "voc_min": 37.0,
        "voc_max": 37.8,
        "isc_min": 8.40,
        "isc_max": 8.63,
        "cable_length": 1100,                         # 43.31 in (1100 mm)
        "frame": "Anodized Aluminum",
        "pdf_filename": "Yingli_YGE-245_245W.pdf",
    },
 
    # ── Yingli_YL-Pb-2_215-230W.pdf ──────────────────────────────────────────
    # Polycrystalline (multicrystalline), 60-cell (156×156 mm).
    # Covers YL215~230 Pb-2 (215–230 W); +/-3% power tolerance.
    # Cables: positive 1200 mm / negative 1200 mm (symmetric, both Nanyang 4 mm²).
    # Frame: robust anodized aluminum alloy.
    {
        "brand": "Yingli",
        "model": "YL215~230 Pb-2",
        "watt_min": 215,
        "watt_max": 230,
        "weight_lbs": round(19.8 * 2.20462, 2),       # 19.8 kg × 2.20462
        "len_in": round(1650 / 25.4, 2),
        "wid_in": round(990 / 25.4, 2),
        "thick_in": round(50 / 25.4, 2),
        "len_mm": 1650,
        "wid_mm": 990,
        "thick_mm": 50,
        "cell_type": "Multicrystalline",
        "voc_min": 36.0,
        "voc_max": 37.0,
        "isc_min": 8.10,
        "isc_max": 8.40,
        "cable_length": 1200,
        "frame": "Anodized Aluminum",
        "pdf_filename": "Yingli_YL-Pb-2_215-230W.pdf",
    },
 
    # ── Yingli_YL245PT-29B_245W.pdf ──────────────────────────────────────────
    # Polycrystalline (multicrystalline), 60-cell; YL235~245PT-29b (235–245 W).
    # Datasheet header labels product "Polycrystalline solar modules"; tech table
    # is headed "Yingli PANDA" (a table format used by the distributor IBC SOLAR —
    # not the Yingli Panda monocrystalline line). Electrical values match the
    # YGE245 Series poly sheets for the same watt bins.
    # Dimensions: 1650×990×50 mm; cable length not stated → None.
    # Frame: not stated in this datasheet → None.
    {
        "brand": "Yingli",
        "model": "YL235~245PT-29b",
        "watt_min": 235,
        "watt_max": 245,
        "weight_lbs": round(19.5 * 2.20462, 2),       # 19.5 kg × 2.20462
        "len_in": round(1650 / 25.4, 2),
        "wid_in": round(990 / 25.4, 2),
        "thick_in": round(50 / 25.4, 2),
        "len_mm": 1650,
        "wid_mm": 990,
        "thick_mm": 50,
        "cell_type": "Multicrystalline",
        "voc_min": 37.0,
        "voc_max": 37.8,
        "isc_min": 8.54,
        "isc_max": 8.63,
        "cable_length": None,                         # not stated in this datasheet
        "frame": None,                                # not stated in this datasheet
        "pdf_filename": "Yingli_YL245PT-29B_245W.pdf",
    },
 
]