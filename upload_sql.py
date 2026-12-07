from urllib.parse import quote_plus
import pandas as pd
from sqlalchemy import create_engine


server = r"MOHAMED\SQLEXPRESS"
database = "depi_db"
excel_path = r"C:\Users\moham\OneDrive\Desktop\final_cleaned.xlsx"

odbc_str = (
    f"DRIVER={{ODBC Driver 17 for SQL Server}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"Trusted_Connection=yes;"
    f"TrustServerCertificate=yes;"
)


engine = create_engine(
    f"mssql+pyodbc:///?odbc_connect={quote_plus(odbc_str)}",
    fast_executemany=True,
)

sheets = [
    "Dim_Date",
    "Dim_Products",
    "Dim_Operator",
    "Dim_Downtime factors",
    "Fact_Line productivity",
    "Fact_Downtime_Long",
]

for sheet in sheets:
    df = pd.read_excel(excel_path, sheet_name=sheet)
    df.columns = [str(c).strip() for c in df.columns]

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce").dt.date

    sql_table_name = sheet.strip().replace(" ", "_")
    df.to_sql(
        sql_table_name,
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=5000,
    )
    print(f"Done -> {sql_table_name}: {len(df)} rows")
