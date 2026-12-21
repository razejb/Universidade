import pandas as pd

# ========= 1) LOAD DATASETS =========
df1 = pd.read_csv("lab2-labor-part1.csv")
df2 = pd.read_csv("lab2-labor-part2.csv")

print("\n=== 1) LOAD ===")
print("df1.shape:", df1.shape)
print("df2.shape:", df2.shape)

# ========= 2-3) PROFILE PER COLUMN (datatype, missing, duplicates, range) =========
def profile(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for col in df.columns:
        s = df[col]
        dtype = str(s.dtype)

        # try numeric conversion (helps detect "numbers as text")
        s_num = pd.to_numeric(s, errors="coerce") if dtype == "object" else s

        is_num = pd.api.types.is_numeric_dtype(s_num)
        minv = s_num.min() if is_num else None
        maxv = s_num.max() if is_num else None

        rows.append({
            "attribute": col,
            "dtype_raw": dtype,
            "n_rows": len(df),
            "missing": int(s.isna().sum()),
            "missing_%": float(s.isna().mean() * 100),
            "unique": int(s.nunique(dropna=True)),
            "dup_in_column": int(s.duplicated().sum()),
            "min": minv,
            "max": maxv
        })
    return pd.DataFrame(rows)

def dataset_summary(df: pd.DataFrame, name: str):
    print(f"\n=== 2) ANALYSIS: {name} ===")
    print("Dimensions:", df.shape)
    print("Duplicated rows:", int(df.duplicated().sum()))
    print("\nDatatypes:\n", df.dtypes)
    print("\nMissing per column:\n", df.isna().sum().sort_values(ascending=False).head(10))

    print(f"\n=== 3) SUMMARY TABLE: {name} ===")
    prof = profile(df)
    # ordena por missing% (mais problemáticas em cima)
    prof = prof.sort_values(["missing_%", "dup_in_column"], ascending=False)
    print(prof.to_string(index=False))
    return prof

prof1 = dataset_summary(df1, "dataset1")
prof2 = dataset_summary(df2, "dataset2")

# ========= 4) SUGGEST TRANSFORMATIONS / DELETIONS (automatic flags) =========
def issues_to_review(df: pd.DataFrame) -> pd.DataFrame:
    issues = []
    for col in df.columns:
        s = df[col]
        dtype = str(s.dtype)
        miss_pct = float(s.isna().mean() * 100)

        # flag: too many missing values
        if miss_pct > 20:
            issues.append((col, "High missing %", f"{miss_pct:.1f}% missing -> consider drop/strong imputation"))

        # flag: object that looks numeric
        if dtype == "object":
            s_num = pd.to_numeric(s, errors="coerce")
            numeric_rate = float(s_num.notna().mean() * 100)
            if numeric_rate > 80:
                issues.append((col, "Numeric stored as text", f"{numeric_rate:.1f}% convertible -> convert to numeric"))

            # flag: leading/trailing spaces
            try:
                if (s.dropna().astype(str).str.contains(r"^\s|\s$", regex=True)).any():
                    issues.append((col, "Text has extra spaces", "Use .str.strip() to normalize"))
            except Exception:
                pass

        # flag: suspicious categories (very rare)
        if dtype == "object":
            vc = s.value_counts(dropna=True)
            if len(vc) > 0:
                rare = vc[vc == 1]
                if len(rare) > 0 and len(vc) > 10:
                    issues.append((col, "Rare categories", "Possible typos -> inspect value_counts"))

    return pd.DataFrame(issues, columns=["attribute", "issue", "suggested_action"])

print("\n=== 4) POTENTIAL ISSUES (dataset1) ===")
print(issues_to_review(df1).to_string(index=False))

print("\n=== 5) POTENTIAL ISSUES (dataset2) ===")
print(issues_to_review(df2).to_string(index=False))

# ========= 6-7) COMPARE COMPATIBILITY =========
print("\n=== 6) COMPARE DATASETS (compatibility) ===")
cols1 = set(df1.columns)
cols2 = set(df2.columns)
print("Columns only in df1:", sorted(list(cols1 - cols2)))
print("Columns only in df2:", sorted(list(cols2 - cols1)))
print("Common columns:", sorted(list(cols1 & cols2)))

# Check if can UNION (append rows)
can_union = cols1 == cols2
print("\nCan UNION (append rows)?", can_union)

# If union is possible, check dtype differences on common columns
common = sorted(list(cols1 & cols2))
dtype_diff = []
for c in common:
    if str(df1[c].dtype) != str(df2[c].dtype):
        dtype_diff.append((c, str(df1[c].dtype), str(df2[c].dtype)))
if dtype_diff:
    print("\nDtype differences in common columns:")
    for d in dtype_diff:
        print(" -", d)
else:
    print("\nNo dtype differences in common columns (raw).")

# ========= 7) APPLY MINIMAL TRANSFORMATIONS FOR COMPATIBILITY (example) =========
# Assumptions: 
# - "?" in dataset2 means missing
# - text columns should be stripped
df2_clean = df2.copy()

# replace "?" with missing (NaN) for object columns
for c in df2_clean.select_dtypes(include="object").columns:
    df2_clean[c] = df2_clean[c].replace("?", pd.NA)

# strip spaces in text columns
for c in df1.select_dtypes(include="object").columns:
    df1[c] = df1[c].astype("string").str.strip()
for c in df2_clean.select_dtypes(include="object").columns:
    df2_clean[c] = df2_clean[c].astype("string").str.strip()

print("\n=== 7) TRANSFORMATIONS APPLIED ===")
print("Assumption: '?' treated as missing (NaN) in dataset2.")
print("Assumption: text normalized with strip().")

# Re-check union compatibility after cleaning
can_union_after = set(df1.columns) == set(df2_clean.columns)
print("Can UNION after cleaning?", can_union_after)

# ========= 8) JOIN/UNION AND ANALYZE FINAL DATASET =========
print("\n=== 8) FINAL INTEGRATION ===")

if can_union_after:
    # align same column order
    df2_clean = df2_clean[df1.columns]
    df_final = pd.concat([df1, df2_clean], ignore_index=True)
    integration_type = "UNION (append rows)"
else:
    # try MERGE if there is an obvious key (ID)
    integration_type = "MERGE (needs key) - not performed automatically"
    df_final = None

print("Integration type:", integration_type)

if df_final is not None:
    print("df_final.shape:", df_final.shape)
    print("Duplicated rows in final:", int(df_final.duplicated().sum()))
    print("\nMissing % (top 10) in final:\n", (df_final.isna().mean()*100).sort_values(ascending=False).head(10))
    print("\n=== Final summary table ===")
    prof_final = profile(df_final).sort_values(["missing_%"], ascending=False)
    print(prof_final.to_string(index=False))

# ========= 9) INCONSISTENCIES / STRANGE VALUES =========
print("\n=== 9) INCONSISTENCIES / STRANGE VALUES (checks) ===")

def strange_values_report(df: pd.DataFrame):
    rep = []
    # numeric: negative values
    for c in df.select_dtypes(include="number").columns:
        neg = int((df[c] < 0).sum())
        if neg > 0:
            rep.append((c, "Negative values", neg, "Inspect; if impossible, set NaN or remove rows"))
    # categorical: very rare values
    for c in df.select_dtypes(include=["object", "string"]).columns:
        vc = df[c].value_counts(dropna=True)
        if len(vc) > 0:
            rare = vc[vc == 1]
            if len(rare) > 0:
                rep.append((c, "Rare categories (count=1)", len(rare), "Possible typos; normalize or group as Other"))
    return pd.DataFrame(rep, columns=["attribute", "issue", "count", "suggested_action"])

if df_final is not None:
    print(strange_values_report(df_final).to_string(index=False))
else:
    print("Final dataset not created (no union + no merge key defined).")
