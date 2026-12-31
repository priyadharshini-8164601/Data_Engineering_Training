import pandas as pd
import random

rng = random.Random(42)
genres = ["Comedy", "Drama", "Action", "Thriller", "Family"]
cities = ["Hyderabad", "Pune", "Mumbai", "Delhi", "Chennai",
          "Kochi", "Jaipur", "Kolkata", "Bengaluru", "Surat"]
slots = ["MORNING", "AFTERNOON", "EVENING", "NIGHT"]
capacity = pd.Series({"A": 150, "B": 120, "C": 90, "D": 60})

films = pd.DataFrame({
    "FilmID": [f"F{i:04d}" for i in range(1, 2001)],
    "Title": [f"Film {i:04d}" for i in range(1, 2001)],
    "Genre": rng.choices(genres, k=2000),
    "Minutes": [rng.randint(80, 165) for _ in range(2000)]
})

rows = []
for i in range(10000):
    screen = "ABCD"[(i // 4) % 4]
    rows.append([
        i + 1, f"2026-01-{1 + i // 400:02d}",
        f"F{rng.randint(1, 1800):04d}", cities[(i // 40) % 10],
        screen, slots[i % 4], rng.randint(0, int(capacity[screen])),
        rng.choice([120, 150, 180, 200, 250]),
        rng.choice(["GOOD", "FAIR", "EXCELLENT", None])
    ])

columns = ["ShowID", "Date", "FilmID", "City", "Screen",
           "Slot", "Tickets", "Price", "Rating"]
jan = pd.DataFrame(rows, columns=columns)

print("--- SECTION 1 ---")
print("1. Shapes (films, jan):", films.shape, jan.shape)
print("   Capacity of screen C:", capacity.loc["C"])
print("   Last five January screenings:\n", jan.iloc[-5:])

short_comedies = films[(films["Genre"] == "Comedy") & (films["Minutes"] < 100)].sort_values("Minutes").head(10)
print("\n2. Shortest 10 Comedies (< 100 mins):\n", short_comedies)

films["Length"] = films["Minutes"].apply(lambda x: "Long" if x >= 120 else "Standard")
print("\n3. Films with Length column:\n", films.head())

print("\n--- SECTION 2 ---")
types = {name: "string" for name in columns}
types["ShowID"] = "int32"
raw = pd.read_csv("Screenings.csv", dtype=types, na_values=["?", "-"])
print("Raw CSV shape:", raw.shape)

print("\n1. First & Last 5 rows:")
print(raw.head())
print(raw.tail())
print(raw.info())
print(raw.dtypes)

missing_counts = raw.isna().sum()
print("\n2. Missing values by column:\n", missing_counts)
print("   Column with most missing values:", missing_counts.idxmax())

print("\n3. Unique values for formatting check:")
print("   Screen:", raw["Screen"].unique())
print("   Slot:", raw["Slot"].unique())
print("   Rating:", raw["Rating"].unique())

duplicate_rows = raw[raw.duplicated(keep=False)]
print("\n4. Total rows involved in duplicates (both copies):", len(duplicate_rows))
raw_dedup = raw.drop_duplicates()
print("   Deduplicated CSV row count:", len(raw_dedup))

shows = pd.concat([jan, raw_dedup], ignore_index=True)
print("\n5. Combined 'shows' shape (Checkpoint 108,000):", shows.shape)
print("   Is ShowID unique?:", shows["ShowID"].is_unique)

print("\n--- SECTION 3 ---")
for col in ["FilmID", "City", "Screen", "Slot", "Rating"]:
    shows[col] = shows[col].astype("string").str.strip()

shows["City"] = shows["City"].str.title()
for col in ["FilmID", "Screen", "Slot", "Rating"]:
    shows[col] = shows[col].str.upper()

shows["Slot"] = shows["Slot"].replace({
    "am": "MORNING",
    "pm": "AFTERNOON",
    "eve": "EVENING"
})

shows["Rating"] = shows["Rating"].replace("", pd.NA).fillna("UNKNOWN")

print("4. Missing BEFORE conversion:\n", shows[["Tickets", "Price", "Date"]].isna().sum())
shows["Tickets"] = pd.to_numeric(shows["Tickets"], errors="coerce")
shows["Price"] = pd.to_numeric(shows["Price"], errors="coerce")
shows["Date"] = pd.to_datetime(shows["Date"], errors="coerce")
print("   Missing AFTER conversion:\n", shows[["Tickets", "Price", "Date"]].isna().sum())

shows = shows.dropna(subset=["FilmID", "Date", "Tickets", "Price"]).copy()
print("Step 1 - After dropping missing FilmID/Date/Tickets/Price (Expect 105,700):", len(shows))

shows["Tickets"] = shows["Tickets"].astype("int64")
shows["Price"] = shows["Price"].astype("int64")
print("Step 2 - Converted Tickets & Price to int64:", len(shows))

shows["Capacity"] = shows["Screen"].map(capacity)
print("Step 3 - Mapped Screen to Capacity:", len(shows))

shows = shows[(shows["Tickets"] >= 0) & (shows["Tickets"] <= shows["Capacity"]) & (shows["Price"] > 0)]
print("Step 4 - Kept valid Tickets (0..Capacity) & positive Price:", len(shows))

clean = shows.reset_index(drop=True)
print("Step 5 - Final 'clean' row count (Expect 104,800):", len(clean))

print("\n--- SECTION 4 ---")
left_join = pd.merge(clean, films, on="FilmID", how="left", indicator=True)
unknown_codes = left_join[left_join["_merge"] == "left_only"]["FilmID"].value_counts()
print("1. Unknown FilmIDs in screenings & counts:\n", unknown_codes)

right_join = pd.merge(clean, films, on="FilmID", how="right", indicator=True)
no_screenings = right_join[right_join["_merge"] == "right_only"]["Title"]
print("\n2. Catalogue titles with no screenings (Count =", len(no_screenings), "):\n", no_screenings.tolist())

outer_join = pd.merge(clean, films, on="FilmID", how="outer", indicator=True)
print("\n3. Outer join _merge counts (Expect both=104400, left_only=400, right_only=50):\n", outer_join["_merge"].value_counts())

report = pd.merge(clean, films, on="FilmID", how="inner")
print("\n4. Inner join 'report' shape:", report.shape)

print("\n--- SECTION 5 ---")
report["Revenue"] = report["Tickets"] * report["Price"]
report["OccupancyPct"] = (report["Tickets"] / report["Capacity"]) * 100

print("Checkpoint Totals -> Tickets:", report["Tickets"].sum(), "| Revenue:", report["Revenue"].sum())

hyd_top10 = (
    report[(report["City"] == "Hyderabad") & (report["Slot"] == "EVENING") & (report["OccupancyPct"] >= 90)]
    .sort_values("Revenue", ascending=False)
    .head(10)[["Date", "Title", "Revenue", "OccupancyPct"]]
)
print("\n2. Top 10 Hyderabad Evening Screenings (>=90% Occupancy):\n", hyd_top10)

film_summary = (
    report.groupby(["FilmID", "Title"], as_index=False)
    .agg(Shows=("ShowID", "count"), TotalTickets=("Tickets", "sum"), TotalRevenue=("Revenue", "sum"))
    .sort_values("TotalRevenue", ascending=False)
)
print("\n3. Top 5 Films by Revenue:\n", film_summary.head(5))

city_genre_summary = (
    report.groupby(["City", "Genre"], as_index=False)
    .agg(TotalRevenue=("Revenue", "sum"), AvgOccupancyPct=("OccupancyPct", "mean"))
)
city_genre_summary["AvgOccupancyPct"] = city_genre_summary["AvgOccupancyPct"].round(2)
print("\n4. City & Genre Performance (First 10 rows):\n", city_genre_summary.head(10))

report["CityTotalRevenue"] = report.groupby("City")["Revenue"].transform("sum")
print("\n5. Row count after transform('sum'):", len(report))

slot_summary = (
    report.groupby("Slot", as_index=False)
    .agg(TotalTickets=("Tickets", "sum"), TotalRevenue=("Revenue", "sum"))
    .sort_values("TotalTickets", ascending=False)
)
slot_summary["TicketRank"] = slot_summary["TotalTickets"].rank(ascending=False).astype(int)
slot_summary["RevenueRank"] = slot_summary["TotalRevenue"].rank(ascending=False).astype(int)
print("\n6. Slot Performance & Rankings:\n", slot_summary)

print("\n--- SECTION 6 ---")
pivot_table = report.pivot_table(
    index="City",
    columns="Slot",
    values="Revenue",
    aggfunc="sum",
    fill_value=0
)
print("1. Pivot Table (10x4):\n", pivot_table)

melted_data = pivot_table.reset_index().melt(
    id_vars="City",
    var_name="Slot",
    value_name="Revenue"
)
print("\n2. Melted Data (40 rows, first 10):\n", melted_data.head(10))

rev_report = report["Revenue"].sum()
rev_pivot = pivot_table.values.sum()
rev_melted = melted_data["Revenue"].sum()
print(f"\n3. Revenue Reconciliation -> Report: {rev_report} | Pivot: {rev_pivot} | Melted: {rev_melted}")

report.to_csv("MatchedShows.csv", index=False)
melted_data.to_csv("CitySlotRevenue.csv", index=False)
print("\n4. Successfully exported 'MatchedShows.csv' and 'CitySlotRevenue.csv'.")
