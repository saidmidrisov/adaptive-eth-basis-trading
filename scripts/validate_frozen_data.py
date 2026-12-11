#!/usr/bin/env python3
"""Validate the frozen CSV files bundled in data/ and verify their SHA-256 hashes."""
from pathlib import Path
import hashlib, sys
import pandas as pd
EXPECTED = {
    "spot_hourly.csv": 25558,
    "perpetual_4h_raw.csv": 4937,
    "funding_hourly.csv": 20035,
    "aligned_price_data.csv": 4934,
}
def main(folder="data"):
    base=Path(folder); manifest=base/"SHA256SUMS.txt"; errors=[]
    hashes={}
    if manifest.exists():
        for line in manifest.read_text().splitlines():
            parts=line.split(None,1)
            if len(parts)==2: hashes[parts[1].strip().lstrip('*')]=parts[0]
    else: errors.append("Missing SHA256SUMS.txt")
    for name,nrows in EXPECTED.items():
        path=base/name
        if not path.exists(): errors.append(f"Missing {name}"); continue
        actual=hashlib.sha256(path.read_bytes()).hexdigest()
        if len(pd.read_csv(path))!=nrows: errors.append(f"{name}: expected {nrows} rows")
        if name in hashes and hashes[name]!=actual: errors.append(f"{name}: SHA-256 mismatch")
        print(f"{name}: rows={len(pd.read_csv(path))}, sha256={'OK' if hashes.get(name)==actual else 'NOT VERIFIED'}")
    if errors: print("\n".join(errors)); return 1
    print("Frozen data structure and recorded hashes verified. This does not independently reproduce the notebook calculations.")
    return 0
if __name__=="__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv)>1 else "data"))
