"""Create a tiny synthetic dataset to smoke-test the pipeline.

This is generated example data, NOT a real government dataset and NOT for
reporting model performance.
"""
from pathlib import Path
import pandas as pd

EXAMPLES = {
    "Municipal Services": [
        "Garbage has not been collected from our street for several days",
        "The public drainage is blocked near the market",
        "Street lights are not working in our neighbourhood",
        "There is a pothole on the main road",
        "Please repair the damaged footpath near the bus stop",
        "The community park is not being maintained",
    ],
    "Water Supply": [
        "There is no water supply in our apartment since yesterday",
        "Water pipeline is leaking outside our house",
        "The drinking water has a bad smell",
        "Our area receives very low water pressure",
        "Please repair the broken public water tap",
        "Water tanker has not arrived as scheduled",
    ],
    "Electricity": [
        "Power outage in our locality for many hours",
        "The electric pole has a dangerous exposed wire",
        "Our electricity meter is showing an incorrect reading",
        "Voltage is fluctuating throughout the evening",
        "A transformer is making loud noises",
        "Please restore the electricity connection",
    ],
    "Public Transport": [
        "The city bus did not arrive at the scheduled time",
        "The bus stop shelter is damaged",
        "There are not enough buses on this route",
        "The bus driver skipped our stop",
        "Please add a bus service to the village",
        "The public bus is overcrowded every morning",
    ],
    "Public Health": [
        "The local government clinic is closed during working hours",
        "Please arrange mosquito control in our area",
        "The public health centre has no doctor today",
        "There is stagnant water causing mosquito breeding",
        "The vaccination centre needs more staff",
        "Please inspect unhygienic conditions near the food market",
    ],
}
rows = [
    {"complaint_text": text, "department": department}
    for department, texts in EXAMPLES.items()
    for text in texts
]
out = Path("data/demo_complaints.csv")
out.parent.mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows).to_csv(out, index=False)
print(f"Wrote {len(rows)} synthetic examples to {out}")
print("Warning: demo data is only for pipeline smoke tests.")
