# 🥛 Dairy Process Map — Flow, SIPOC, RACI & Deviation Swimlane (Python)

A one-page map of a pasteurized milk plant, generated from CSV files. It shows where food safety is controlled, who is responsible, and what happens when a critical limit is missed.

![Process map](images/process_map.png)

| Diagram | Question it answers |
|---|---|
| Process flow with CCP / OPRP / PRP | Where are hazards controlled? |
| SIPOC | What goes in, what comes out, and for whom? |
| RACI matrix | Who does the work and who is accountable? |
| Deviation swimlane | What happens when a CCP limit is not met? |

The build script stops if any RACI activity does not have exactly one **A** and at least one **R**.

## Run
```
pip install playwright
playwright install chromium
python build.py
```
Edit the files in `data/` to adapt the flow, SIPOC or RACI. The swimlane is defined in `build.py`.

## Note
This is an illustrative example, not a validated HACCP plan. Control points and limits must come from each plant's own hazard analysis and local regulations.

Related: [raw-milk-reception-qc](https://github.com/Zohashz/raw-milk-reception-qc)
