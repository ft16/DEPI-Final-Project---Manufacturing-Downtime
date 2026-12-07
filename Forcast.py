import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

excel_file = "final_cleaned.xlsx"

xl = pd.ExcelFile(excel_file)
print("Available sheets:", xl.sheet_names)
  

def normalize_name(name):
  return " ".join(name.lower().replace("_", " ").split())


sheet_map = {normalize_name(s): s for s in xl.sheet_names}

  
def load_sheet(target_name):
  key = normalize_name(target_name)
  if key in sheet_map:
    return pd.read_excel(xl, sheet_name=sheet_map[key])
  raise ValueError(
      f"Sheet '{target_name}' not found. Available: {xl.sheet_names}"
  )


fact_line_productivity = load_sheet("Fact_Line productivity")
fact_downtime_long = load_sheet("Fact_Downtime_Long")
dim_products = load_sheet("Dim_Products")
dim_operator = load_sheet("Dim_Operator")

downtime_per_batch = (
    fact_downtime_long.groupby("Batch", as_index=False)["Minutes"]
    .sum()
    .rename(columns={"Minutes": "Actual_Downtime_Minutes"})
)


df = (
    fact_line_productivity.merge(downtime_per_batch, on="Batch", how="left")
    .merge(
        dim_products[["Product", "Min batch time"]].drop_duplicates(
            subset=["Product"]
        ),
        on="Product",
        how="left",
    )
    .merge(
        dim_operator[["Operator"]].drop_duplicates(subset=["Operator"]),
        on="Operator",
        how="left",
    )
)

df["Actual_Downtime_Minutes"] = df["Actual_Downtime_Minutes"].fillna(0)
df["Batch_Key"] = df["Batch"].astype(str).str.strip()

numeric_features = ["Service Duration", "Min batch time"]
categorical_features = ["Product", "Operator"]
target_col = "Actual_Downtime_Minutes"

X = df[numeric_features + categorical_features]
y = df[target_col]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "num",
            Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler()),
            ]),
            numeric_features,
        ),
        (
            "cat",
            Pipeline([
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("onehot", OneHotEncoder(handle_unknown="ignore")),
            ]),
            categorical_features,
        ),
    ]
)

model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", LinearRegression()),
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model.fit(X_train, y_train)
y_pred_test = model.predict(X_test)

print(f"MAE: {mean_absolute_error(y_test, y_pred_test):.2f}")
print(f"R2:  {r2_score(y_test, y_pred_test):.3f}")

df["Predicted_Downtime_Minutes"] = (
    pd.Series(model.predict(X), index=df.index).clip(lower=0).round(2)
)
predictions_out = df[["Batch", "Batch_Key", "Predicted_Downtime_Minutes"]]
predictions_out.to_csv("Dim_downtime_predictions.csv", index=False)

print("Saved: Dim_downtime_predictions.csv | Rows:", len(predictions_out))
