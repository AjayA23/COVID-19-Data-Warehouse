import pandas as pd
import mysql.connector

# ============================================================
# COVID-19 DATA WAREHOUSE - WHO DATASET ETL
# ============================================================

FILE_PATH = "WHO-COVID-19-global-daily-data.csv"


# ============================================================
# 1. EXTRACT
# ============================================================

print("\nLoading WHO COVID-19 dataset...")

df = pd.read_csv(FILE_PATH)

print("Dataset Loaded")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nColumns:")
print(df.columns.tolist())


# ============================================================
# 2. TRANSFORM / CLEANING
# ============================================================

print("\nStarting data cleaning...")

# Convert date
df["Date_reported"] = pd.to_datetime(
    df["Date_reported"],
    errors="coerce"
)

# Remove invalid dates
df = df.dropna(subset=["Date_reported"])


# Clean country names
df["Country"] = (
    df["Country"]
    .astype(str)
    .str.strip()
)


# Clean WHO region
df["WHO_region"] = (
    df["WHO_region"]
    .astype(str)
    .str.strip()
)


# Country code
df["Country_code"] = (
    df["Country_code"]
    .fillna("")
    .astype(str)
    .str.strip()
)


# Numeric columns
numeric_columns = [
    "New_cases",
    "Cumulative_cases",
    "New_deaths",
    "Cumulative_deaths"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    ).fillna(0)


# Remove duplicate records
df = df.drop_duplicates(
    subset=[
        "Date_reported",
        "Country"
    ]
)


print("Cleaning Completed")
print("Final Rows:", len(df))


# ============================================================
# 3. MYSQL CONNECTION
# ============================================================

print("\nConnecting to MySQL...")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ajay@2302",
    database="covid_data_warehouse"
)

cursor = connection.cursor()

print("Connected to MySQL")


# ============================================================
# 4. CREATE DIM_DATE
# ============================================================

print("\nLoading Date Dimension...")

dates = df["Date_reported"].drop_duplicates()


for date in dates:

    date_id = int(
        date.strftime("%Y%m%d")
    )

    sql = """
    INSERT IGNORE INTO dim_date
    (
        date_id,
        full_date,
        day,
        month,
        month_name,
        quarter,
        year
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    cursor.execute(
        sql,
        (
            date_id,
            date.date(),
            date.day,
            date.month,
            date.strftime("%B"),
            ((date.month - 1) // 3) + 1,
            date.year
        )
    )


connection.commit()

print("Date Dimension Loaded")


# ============================================================
# 5. CREATE DIM_COUNTRY
# ============================================================

print("\nLoading Country Dimension...")

countries = (
    df[
        [
            "Country",
            "Country_code",
            "WHO_region"
        ]
    ]
    .drop_duplicates(
        subset=["Country"]
    )
)


for _, row in countries.iterrows():

    sql = """
    INSERT INTO dim_country
    (
        country_name,
        country_code,
        who_region
    )
    VALUES (%s, %s, %s)
    """

    cursor.execute(
        sql,
        (
            row["Country"],
            row["Country_code"],
            row["WHO_region"]
        )
    )


connection.commit()

print("Country Dimension Loaded")


# ============================================================
# 6. CREATE COUNTRY LOOKUP
# ============================================================

cursor.execute(
    """
    SELECT
        country_id,
        country_name
    FROM dim_country
    """
)

country_map = {
    name: country_id
    for country_id, name in cursor.fetchall()
}


# ============================================================
# 7. LOAD FACT_COVID
# ============================================================

print("\nLoading COVID Fact Table...")

insert_query = """
INSERT INTO fact_covid
(
    date_id,
    country_id,
    new_cases,
    cumulative_cases,
    new_deaths,
    cumulative_deaths
)
VALUES (%s, %s, %s, %s, %s, %s)
"""


count = 0


for _, row in df.iterrows():

    country_id = country_map.get(
        row["Country"]
    )

    if country_id is None:
        continue


    date_id = int(
        row["Date_reported"].strftime("%Y%m%d")
    )


    cursor.execute(
        insert_query,
        (
            date_id,
            country_id,
            int(row["New_cases"]),
            int(row["Cumulative_cases"]),
            int(row["New_deaths"]),
            int(row["Cumulative_deaths"])
        )
    )


    count += 1


    # Commit every 10,000 rows
    if count % 10000 == 0:

        connection.commit()

        print(
            f"Loaded {count:,} records..."
        )


connection.commit()

print("\nFact Table Loaded")
print("Total records:", count)


# ============================================================
# 8. CLOSE CONNECTION
# ============================================================

cursor.close()
connection.close()


print("\n======================================")
print("COVID-19 ETL COMPLETED SUCCESSFULLY")
print("======================================")