from pathlib import Path
import subprocess
import sys
import pandas as pd


def test_demo_data_generator_creates_valid_csv(tmp_path):
    script = Path(__file__).parents[1] / "src" / "make_demo_data.py"
    subprocess.run([sys.executable, str(script)], cwd=tmp_path, check=True)
    data = pd.read_csv(tmp_path / "data" / "demo_complaints.csv")
    assert {"complaint_text", "department"}.issubset(data.columns)
    assert len(data) >= 20
    assert data.department.nunique() >= 2
