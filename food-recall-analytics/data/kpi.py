"""Computes the figures shown on the maps from the source project repositories.
Clone them into one folder and run:  SOURCE_DIR=/path/to/folder python kpi.py"""
import json, os
from pathlib import Path
HERE = Path(__file__).parent.resolve()
import pandas as pd
from nb import run, ROOT
def save(folder, headline, steps):
    (HERE/folder/"data"/"kpi.json").write_text(json.dumps({"headline": headline, "steps": steps}, indent=1), encoding="utf-8")
pc = lambda x: f"{x:.1%}"

d = run("raw-milk-reception-qc", "raw_milk_reception_qc.ipynb")["df"]
save("raw-milk-reception", f"{len(d):,} samples · {pc(d.Rejected.mean())} rejected (simulated data)",
     {3: f"{pc(d.r_temp.mean())} arrive above 8 °C", 4: f"{int(d.r_antibiotic.sum())} positive samples ({pc(d.r_antibiotic.mean())})",
      5: f"{int(d.flag_water.sum())} added-water, {int(d.flag_neut.sum())} neutralizer flags",
      6: f"{pc(d.r_tbc.mean())} over bacterial count limit", 7: f"{pc(d.Rejected.mean())} of samples rejected"})

d = run("food-colorant-qc-python", "colorant_qc_analysis.ipynb")["df"]
save("food-colorant", f"{len(d):,} batches · {pc(d.nc_dE.sum()/d.dE00.notna().sum())} off-shade (simulated data)",
     {6: f"{int(d.nc_dE.sum())} batches above ΔE00 1.5", 7: f"{int(d.nc_strength.sum())} batches outside 95–105%",
      9: f"{int((d.Release_Decision=='Rework').sum())} rework, {int((d.Release_Decision=='Reject').sum())} rejected"})

x = pd.read_excel(ROOT/"dairy-qc-powerbi-dashboard/DairyFlow_QC_Production_Dataset.xlsx", sheet_name=None)
q, t = x["Fact_QC"], x["Fact_Downtime"].groupby("Downtime_Reason").Duration_Minutes.sum()
h = lambda r: f"{t[r]/60:.1f} h downtime: {r.lower().replace('cip', 'CIP')}"
save("dairy-packaging", f"OEE {pc(x['Fact_Production'].OEE.mean())} · {t.sum()/60:.0f} h downtime, of which mechanical failure {t['Mechanical Failure']/60:.0f} h (simulated data)",
     {1: h("Raw Material Shortage"), 2: h("CIP / Cleaning"), 4: h("Changeover / Format Change"),
      7: f"{pc(q.OutOfSpec_Flag.mean())} of batches out of spec; {h('Quality Hold')}"})

x = pd.read_excel(ROOT/"roastiq-coffee-qc-dashboard/RoastIQ_Coffee_QC_Dataset.xlsx", sheet_name=None)
q, t = x["Fact_Cupping"], x["Fact_Downtime"].groupby("Reason").Duration.sum()/60
save("coffee-roasting", f"OEE {pc(x['Fact_RoastingLine'].OEE.mean())} · {t.sum():.0f} h downtime, of which mechanical failure {t['Mechanical Failure']:.0f} h (simulated data)",
     {1: f"{t['Green Bean Intake Delay']:.1f} h intake delay; {pc((q.Moisture_pct>12.5).mean())} of lots >12.5% moisture",
      4: f"Average roast {x['Fact_RoastingLine'].Avg_Roast_Temp_C.mean():.0f} °C", 5: f"{t['Roaster Cooling Cycle']:.1f} h cooling-cycle downtime",
      6: f"{pc(q.Specialty_Flag.mean())} of lots score 80+", 7: f"{t['Grinder Changeover']:.1f} h grinder changeover",
      8: f"{t['Bag Sealing Fault']:.1f} h sealing faults"})

w = pd.read_excel(ROOT/"bakery-waste-copq-powerbi/Bakery_Waste_Cost_Dataset.xlsx", sheet_name="Fact_Waste").groupby("Cause_ID").Waste_kg.sum()
k = lambda *c: f"{w[list(c)].sum()/1000:.1f} t waste"
save("industrial-bakery", f"{w.sum()/1000:.0f} t waste · total cost of poor quality €1.28M (simulated data)",
     {3: k("C03")+" (start-up & changeover)", 4: k("C01","C02")+" (scrap, off-weight dough)", 6: k("C04","C05","C06")+" (burnt, raw, misshapen)",
      7: k("C07")+" (broken product)", 8: k("C09")+" (detector & vision rejects)", 9: k("C08","C10")+" (underweight, seal, label)"})

r = pd.read_csv(ROOT/"food-recall-analytics/recalls_clean.csv")
r = r[r.year >= 2012]  # same scope as the dashboard: 2012 onwards
save("food-recall-analytics", f"{len(r):,} records · {r.event_id.nunique():,} events (openFDA data, 2012 onwards)",
     {2: f"{len(r):,} records", 3: f"{r.event_id.nunique():,} events", 4: f"{pc((r.hazard_category=='Other / unclear').mean())} unclear",
      7: f"{pc(r.is_class_I.mean())} Class I; median {r.days_to_classification.median():.0f} days to classify"})
