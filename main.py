with open("input_data.csv", "r", encoding="utf-8") as f:
    rows = [line.strip().split(",") for line in f if line.strip()]


data = [(r[0], r[1], int(r[2])) for r in rows[1:]]


current_region = None
max_val = max(x[2] for x in data)
scale = 50 / max_val

for region, city, value in data:

    if region != current_region:
        current_region = region
        print(f"\n=== {region} ===")

    bar = "#" * int(value * scale)
    print(f"{city:25} | {bar} {value}")
