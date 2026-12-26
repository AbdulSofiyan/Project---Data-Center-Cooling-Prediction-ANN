import pandas as pd
from pathlib import Path

# ==========================================
# CONFIGURATION
# ==========================================
DATA_DIR = Path("data/raw")
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

FILES = {
    "inlet":  "Marconi_A2_Inlet_Air_Temp.csv.gz",
    "outlet": "Marconi_A2_Outlet_Air_Temp.csv.gz",
    "power":  "Marconi_A2_Power_Consumption.csv.gz"
}

INTERVAL = "5min"
NODE = None          # will be set automatically

def load_sensor(name: str, node: str) -> pd.Series:
    filename = FILES[name]
    header = pd.read_csv(DATA_DIR / filename, compression="gzip", nrows=0)
    timestamp_col = header.columns[0]

    df = pd.read_csv(
        DATA_DIR / filename,
        compression="gzip",
        usecols=[timestamp_col, node]
    )
    df.columns = ["timestamp", name]
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df[name] = pd.to_numeric(df[name], errors="coerce")
    df = df.dropna(subset=["timestamp"])
    return df.groupby("timestamp")[name].mean().sort_index()

def main():
    # Find common nodes
    headers = {}
    for name, filename in FILES.items():
        headers[name] = pd.read_csv(DATA_DIR / filename, compression="gzip", nrows=0).columns.tolist()

    common_nodes = sorted(
        set(headers["inlet"][1:]) &
        set(headers["outlet"][1:]) &
        set(headers["power"][1:])
    )

    global NODE
    NODE = common_nodes[0]
    print(f"Selected node: {NODE}")
    print(f"Total common nodes: {len(common_nodes)}")

    # Load and merge
    inlet  = load_sensor("inlet", NODE)
    outlet = load_sensor("outlet", NODE)
    power  = load_sensor("power", NODE)

    data = pd.concat([inlet, outlet, power], axis=1, join="inner")
    data = data.sort_index()
    data = data.resample(INTERVAL).mean()
    data = data.interpolate(method="time", limit=2, limit_area="inside")
    data = data.dropna()

    data = data[
        (data["inlet"] > 0) &
        (data["outlet"] > 0) &
        (data["power"] >= 0)
    ]

    # Save
    output_path = OUTPUT_DIR / "merged_sensor_data.csv"
    data.to_csv(output_path)
    print(f"\nMerged data saved to: {output_path}")
    print(f"Shape: {data.shape}")
    print(data.head())

if __name__ == "__main__":
    main()