import pandas as pd
import re

df = pd.read_excel("signup.xls")
print("Original Records: ", len(df))

df.columns = df.columns.str.strip().str.lower().str.replace(" ","_")

print("Columns: ", df.columns)



# Standardize Date

df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")

df["signup_date"] = df["signup_date"].dt.strftime("%Y-%m-%d")



# Remove Low Quality Data

def is_low_quality(row):
    patterns = ["test", "dummy", "abc", "123"]

    for value in row.astype(str):

        for pattern in patterns:

            if re.search(pattern, value, re.IGNORECASE):

                return True
    return False        
        
df["is_low_quality"] = df.apply(is_low_quality, axis=1)

df["is_low_quality"] = df["is_low_quality"].astype(bool)

quarantine_df = df[df["is_low_quality"]]
clean_df = df[~df["is_low_quality"]]


# Email Based Duplication

clean_df["email"] = clean_df["email"].str.strip().str.lower()

clean_df = clean_df.sort_values(by="signup_date", ascending=False)

multi_plan = clean_df.groupby("email") ["plan"].nunique().reset_index()
multi_plan["is_multi_plan"] = multi_plan["plan"] > 1

clean_df = clean_df.merge(
    multi_plan[["email", "is_multi_plan"]],
    on="email",
    how="left"
)

clean_df = clean_df.drop_duplicates(subset=["email"], keep="first")


# Export Files

clean_df.drop(columns=["is_low_quality"], inplace=True, errors="ignore")
quarantine_df.drop(columns=["is_low_quality"], inplace=True, errors="ignore")

clean_df.to_csv("members_final.csv", index=False)
quarantine_df.to_csv("quarantine.csv", index=False)

print("Cleaning Completed ")
print("Final records:", len(clean_df))
print("Quarantine records :", len(quarantine_df))