"""Run this cell in the ORIGINAL Google Colab kernel after restoring source arrays.
It intentionally requires the original in-memory objects; it does not re-fetch data.
"""
from pathlib import Path
import hashlib, json, zipfile
from datetime import datetime, timezone

def freeze(namespace, out="frozen_eth_data"):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    required=["spot_eth_raw","perp_4h","historical_funding","aave_lending"]
    absent=[n for n in required if n not in namespace]
    if absent: raise RuntimeError("Original session arrays unavailable: "+", ".join(absent))
    frames={
        "spot.csv":namespace["spot_eth_raw"].rename("spot_price").to_frame(),
        "perp.csv":namespace["perp_4h"][["perp_open"]],
        "funding.csv":namespace["historical_funding"].rename(columns={"rate":"funding_rate"})[["funding_rate"]],
        "aave.csv":namespace["aave_lending"][["supply_apy"]],
    }
    counts={"spot.csv":25560,"perp.csv":5000,"funding.csv":20024,"aave.csv":365}
    meta={"exported_at_utc":datetime.now(timezone.utc).isoformat(),"provenance":"Original Colab kernel; verify this is the exact final run.","files":{}}
    for name,df in frames.items():
        df=df.sort_index()
        if len(df)!=counts[name] or df.index.has_duplicates:
            raise ValueError(f"{name}: expected {counts[name]} unique rows, got {len(df)}")
        df.rename_axis("time").to_csv(out/name)
        meta["files"][name]={"rows":len(df),"start":str(df.index.min()),"end":str(df.index.max()),"sha256":hashlib.sha256((out/name).read_bytes()).hexdigest()}
    (out/"manifest.json").write_text(json.dumps(meta,indent=2),encoding="utf-8")
    archive=out.with_suffix(".zip")
    with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED) as z:
        for name in [*frames,"manifest.json"]: z.write(out/name,name)
    return archive

archive=freeze(globals())
print("Created:",archive)
