#!/usr/bin/env python3
"""Download OWID country-year CSVs and create a merged vaccination/child-mortality panel.

Run:
    pip install -r requirements.txt
    python src/collect_data.py

The script stores source CSVs under data/raw/ and a merged panel under
 data/processed/. It does not overwrite the manually curated aggregate snapshot
 in data/observed_global_regional_indicators.csv.
"""
from pathlib import Path
from datetime import date
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
RAW.mkdir(parents=True, exist_ok=True)
PROCESSED.mkdir(parents=True, exist_ok=True)

BASE = "https://ourworldindata.org/grapher/"
SOURCES = {
    "dtp3": BASE + "share-of-children-immunized-dtp3.csv?v=1&csvType=full&useColumnShortNames=false",
    "infant_mortality": BASE + "infant-mortality.csv?v=1&csvType=full&useColumnShortNames=false",
    "under5_mortality": BASE + "under-5-mortality-rate-sdgs.csv?v=1&csvType=full&useColumnShortNames=false",
}

def download(name: str, url: str) -> pd.DataFrame:
    path = RAW / f"{name}.csv"
    df = pd.read_csv(url, storage_options={"User-Agent": "OWID data fetch/1.0"})
    df.to_csv(path, index=False)
    print(f"[downloaded] {name}: {len(df):,} rows -> {path.relative_to(ROOT)}")
    return df

def value_column(df: pd.DataFrame) -> str:
    excluded = {"Entity", "Code", "Year", "Day"}
    candidates = [c for c in df.columns if c not in excluded]
    if len(candidates) != 1:
        raise ValueError(f"Expected one indicator column, found {candidates}")
    return candidates[0]

def standardize(name: str, df: pd.DataFrame) -> pd.DataFrame:
    col = value_column(df)
    out = df[["Entity", "Code", "Year", col]].copy()
    out = out.rename(columns={col: name, "Entity": "entity", "Code": "iso3", "Year": "year"})
    out["year"] = pd.to_numeric(out["year"], errors="coerce")
    out[name] = pd.to_numeric(out[name], errors="coerce")
    return out.dropna(subset=["year"])

def main() -> None:
    frames = {}
    for name, url in SOURCES.items():
        frames[name] = standardize(name, download(name, url))

    panel = frames["dtp3"]
    for name in ("infant_mortality", "under5_mortality"):
        panel = panel.merge(frames[name], on=["entity", "iso3", "year"], how="outer")

    panel = panel.sort_values(["entity", "year"])
    out = PROCESSED / "country_year_vaccination_child_mortality.csv"
    panel.to_csv(out, index=False)
    metadata = {
        "retrieved_on": date.today().isoformat(),
        "sources": SOURCES,
        "rows": int(len(panel)),
        "columns": list(panel.columns),
        "note": "Outer join by OWID entity, ISO3 code, and year; missing values are retained as blank.",
    }
    (PROCESSED / "collection_metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"[complete] merged panel: {len(panel):,} rows -> {out.relative_to(ROOT)}")
    print("[complete] collection metadata saved.")

if __name__ == "__main__":
    main()
