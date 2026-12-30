import urllib.request
import json
import pandas as pd

url = "https://api.worldbank.org/v2/country?format=json&per_page=400"

NON_SOVEREIGN = {
    "ABW", "ASM", "BMU", "CHI", "CUW", "CYM", "FRO", "GIB", "GRL", "GUM",
    "HKG", "IMN", "MAC", "MAF", "MNP", "NCL", "PRI", "PSE", "PYF", "SXM",
    "TCA", "VGB", "VIR",
}

response = urllib.request.urlopen(url)
raw = response.read()
data = json.loads(raw)

rows = []
for entry in data[1]:
    if entry["region"]["value"].strip() == "Aggregates":
        continue
    if entry["id"] in NON_SOVEREIGN:
        continue
    rows.append({
        "iso3": entry["id"],
        "name": entry["name"],
        "region": entry["region"]["value"].strip(),
        "income_group": entry["incomeLevel"]["value"].strip(),
        "latitude": entry["latitude"],
        "longitude": entry["longitude"],
    })

missing = NON_SOVEREIGN - {e["id"] for e in data[1]}
if missing:
    print("Warning, codes not found in source:", missing)

df = pd.DataFrame(rows)
df.to_csv("data/universe.csv", index=False)
print(len(df))
