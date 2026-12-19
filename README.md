# 🗺️ Food Process Maps

Process flow, SIPOC, RACI and swimlane maps for food industry processes, built with Python.

| Map | Related project |
|---|---|
| [Pasteurized milk plant](pasteurized-milk/) | – |
| [Raw milk reception](raw-milk-reception/) | [raw-milk-reception-qc](https://github.com/Zohashz/raw-milk-reception-qc) |
| [Dairy packaging line](dairy-packaging/) | [dairy-qc-powerbi-dashboard](https://github.com/Zohashz/dairy-qc-powerbi-dashboard) |
| [Coffee roasting line](coffee-roasting/) | [roastiq-coffee-qc-dashboard](https://github.com/Zohashz/roastiq-coffee-qc-dashboard) |
| [Industrial bakery](industrial-bakery/) | [bakery-waste-copq-powerbi](https://github.com/Zohashz/bakery-waste-copq-powerbi) |
| [Food colorant plant](food-colorant/) | [food-colorant-qc-python](https://github.com/Zohashz/food-colorant-qc-python) |
| [Food recall analytics (data pipeline)](food-recall-analytics/) | [food-recall-analytics](https://github.com/Zohashz/food-recall-analytics) |

## Run

```
pip install -r requirements.txt
playwright install chromium
cd raw-milk-reception
python build.py
```

The figures on the maps are computed by `kpi.py` from the related project repositories.

## Note

Illustrative examples for portfolio use, not validated HACCP plans. Control points, limits and roles must come from each site's own analysis.

## Pasteurized milk plant

![Pasteurized milk plant](pasteurized-milk/images/process_map.png)

## Raw milk reception

![Raw milk reception](raw-milk-reception/images/process_map.png)

## Dairy packaging line

![Dairy packaging line](dairy-packaging/images/process_map.png)

## Coffee roasting line

![Coffee roasting line](coffee-roasting/images/process_map.png)

## Industrial bakery

![Industrial bakery](industrial-bakery/images/process_map.png)

## Food colorant plant

![Food colorant plant](food-colorant/images/process_map.png)

## Food recall analytics (data pipeline)

![Food recall analytics (data pipeline)](food-recall-analytics/images/process_map.png)

