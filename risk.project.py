import pandas as pd 
df =pd.read_csv(r"C:\Users\kalpe\Downloads\archive\Loan_Default.csv")
# print(df.isna().sum())
# print(df.duplicated())
# print(df["Status"].value_counts(normalize=True) * 100)

missing_percent = (df.isnull().sum()/len(df) * 100)
# print(missing_percent.sort_values(ascending= True).round(2))

# print("Property value missing:",
#       df["property_value"].isnull().sum())

# print("LTV missing:",
#       df["LTV"].isnull().sum())
# print("Both Missing value",
#      ( df["property_value"].isnull() & df["LTV"].isnull()).sum())

# print(df[["loan_amount","property_value","LTV"]].tail(10))

# print(df[
    # df["property_value"].notnull()&df["LTV"].notnull()]
    # [["loan_amount","property_value","LTV"]].head(10))

# df["calculated_LTV"] = (df["loan_amount"]/ df["property_value"])*100

# diffrence = (df["LTV"] - df["calculated_LTV"]).abs()
# print("mismatched LTV recordes",(diffrence > 0.01).sum())

df["LTV_GROUP"] =pd.cut(df["LTV"],
                        bins=[0,60,80,100,float("inf")],
                        labels=["low","medium","high","very high"])

result = df.groupby("LTV_GROUP",observed=True)["Status"].agg(
    Total_Loans = "count",
    Defaults = "sum",
    Default_Rate = "mean"
)
result["Default_Rate"] = result["Default_Rate"] * 100
# print(result)


df["Credit_Score_Group"]=pd.cut(
    df["Credit_Score"],
    bins = [0, 500, 650, 750, 900],
labels = ["Low", "Medium", "Good", "Excellent"])

result =df.groupby("Credit_Score_Group",
                     observed=True)["Status"].agg(
                         total_loans = "count",
                           Defaults="sum",
    Default_Rate="mean" )

result["Default_Rate"] = result["Default_Rate"] * 100

# print(result)
df["Income_Group"] = pd.cut(
    df["income"],
    bins=[0, 25000, 50000, 100000, float("inf")],
    labels=["Low", "Medium", "High", "Very High"]
)

result = df.groupby(
    "Income_Group",
    observed=True
)["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

result["Default_Rate"] = result["Default_Rate"] * 100

# print(result)

# print(df["income"].describe())
# # print(df["income"].value_counts(bins=10).sort_index())
# # print("Missing income:", df["income"].isnull().sum())
# print("Minimum income:", df["income"].min())
# print("Maximum income:", df["income"].max())
# print("Negative income:", (df["income"] < 0).sum())
# print(df["income"].sort_values(ascending=False).head(10))
Q1 = df["income"].quantile(0.25)
Q3 = df["income"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

# print("Q1:", Q1)
# print("Q3:", Q3)
# print("IQR:", IQR)
# print("Lower limit:", lower_limit)
# print("Upper limit:", upper_limit)

# print("Potential outliers:",
#       (df["income"] > upper_limit).sum())

outliers = df[df["income"] > upper_limit]

normal = df[df["income"] <= upper_limit]

# print("Outlier records:", len(outliers))
# print("Normal records:", len(normal))

# print("Outlier default rate:", outliers["Status"].mean() * 100)

# print("Normal default rate:", normal["Status"].mean() * 100)

# print(outliers["income"].describe())

# print("Minimum outlier income:", outliers["income"].min())
# print("Maximum outlier income:", outliers["income"].max())

# print("Outlier records with zero income:", (outliers["income"] == 0).sum())

# print("Income above 50,000:", (df["income"] > 50000).sum())

# print("Income above 1 lakh:", (df["income"] > 100000).sum())

# print("Income above 2 lakh:", (df["income"] > 200000).sum())

income_valid = df[df["income"].notna()]

# income_valid["Income_Category"] = pd.cut(
#     income_valid["income"],
#     bins=[-1, 50000, 100000, 200000, float("inf")],
#     labels=["Below 50K", "50K-1L", "1L-2L", "Above 2L"]
# )

# result = income_valid.groupby("Income_Category", observed=True)["Status"].agg(
#     Total_Loans="count",
#     Defaults="sum",
#     Default_Rate="mean"
# )

# result["Default_Rate"] *= 100

# # print(result)
# print(df["loan_amount"].describe())
# df["Loan_Amount_Group"] = pd.cut(
#     df["loan_amount"],
#     bins=[0, 200000, 300000, 500000, float("inf")],
#     labels=["Low", "Medium", "High", "Very High"]
# )

# result = df.groupby("Loan_Amount_Group", observed=True)["Status"].agg(
#     Total_Loans="count",
#     Defaults="sum",
#     Default_Rate="mean"
# )

# result["Default_Rate"] *= 100

# print(result)
# print(df["dtir1"].describe())

# print("Missing DTI values:", df["dtir1"].isna().sum())
# df["DTI_Group"] = pd.cut(
#     df["dtir1"],
#     bins=[0, 20, 30, 40, 50, float("inf")],
#     labels=["Low", "Moderate", "High", "Very High", "Extremely High"]
# )

# result = df.groupby("DTI_Group", observed=True)["Status"].agg(
#     Total_Loans="count",
#     Defaults="sum",
#     Default_Rate="mean"
# )

# result["Default_Rate"] *= 100

# print(result)\
# low_dti = df[df["dtir1"] <= 20]

# print(low_dti["income"].describe())

# print("Average loan amount:", low_dti["loan_amount"].mean())

# print("Average credit score:", low_dti["Credit_Score"].mean())

# low_dti = df[df["dtir1"] <= 20].copy()

# low_dti["Credit_Group"] = pd.cut(
#     low_dti["Credit_Score"],
#     bins=[0, 500, 650, 750, 900],
#     labels=["Low", "Medium", "Good", "Excellent"]
# )

# result = low_dti.groupby("Credit_Group", observed=True)["Status"].agg(
#     Total_Loans="count",
#     Defaults="sum",
#     Default_Rate="mean"
# )

# result["Default_Rate"] *= 100

# print(result) 
# low_dti = df[df["dtir1"] <= 20].copy()

# low_dti["Loan_Group"] = pd.cut(
#     low_dti["loan_amount"],
#     bins=[0, 200000, 300000, 500000, float("inf")],
#     labels=["Low", "Medium", "High", "Very High"]
# )

# result = low_dti.groupby("Loan_Group", observed=True)["Status"].agg(
#     Total_Loans="count",
#     Defaults="sum",
#     Default_Rate="mean"
# )

# result["Default_Rate"] *= 100

# print(result)

# result = df.groupby("loan_purpose")["Status"].agg(
#     Total_Loans="count",
#     Defaults="sum",
#     Default_Rate="mean"
# )

# result["Default_Rate"] *= 100

# print(result.sort_values("Default_Rate", ascending=False))


# result = df.groupby("loan_type")["Status"].agg(
#     Total_Loans="count",
#     Defaults="sum",
#     Default_Rate="mean"
# )

# result["Default_Rate"] *= 100

# print(result.sort_values("Default_Rate", ascending=False))


# result = df.groupby("Gender")["Status"].agg(
#     Total_Loans="count",
#     Defaults="sum",
#     Default_Rate="mean"
# )

# result["Default_Rate"] *= 100

# print(result.sort_values("Default_Rate", ascending=False))


# result = df.groupby("age", observed=True)["Status"].agg(
#     Total_Loans="count",
#     Defaults="sum",
#     Default_Rate="mean"
# )

# result["Default_Rate"] *= 100

# print(result.sort_values("Default_Rate", ascending=False))


# print(df["rate_of_interest"].describe())

# print("Missing values:", df["rate_of_interest"].isna().sum())

df["Interest_Group"] = pd.cut(
    df["rate_of_interest"],
    bins=[-0.01, 3.5, 4.0, 5.0, float("inf")],
    labels=["Low", "Medium", "High", "Very High"]
)

result = df.groupby("Interest_Group", observed=True)["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

result["Default_Rate"] *= 100

print(result)

valid_interest = df[df["rate_of_interest"].notna()]

print("Total records:", len(valid_interest))
print(valid_interest["Status"].value_counts())
print(valid_interest["Status"].value_counts(normalize=True) * 100)

print(pd.crosstab(
    df["Status"],
    df["rate_of_interest"].isna(),
    margins=True
))


important_columns = [
    "rate_of_interest",
    "income",
    "Credit_Score",
    "loan_amount",
    "property_value",
    "dtir1"
]

# for col in important_columns:
#     print("\n", col)
#     print(pd.crosstab(df["Status"], df[col].isna()))

# for col in ["income", "Credit_Score"]:
#     print("\nColumn:", col)
#     print(pd.crosstab(df["Status"], df[col].isna()))

region_analysis = df.groupby("Region")["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

region_analysis["Default_Rate"] *= 100

# print(region_analysis.sort_values("Default_Rate", ascending=False))


region_analysis = df.groupby("Region")["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

region_analysis["Default_Rate"] *= 100

# print(region_analysis.sort_values("Default_Rate", ascending=False)) 

occupancy_analysis = df.groupby("occupancy_type")["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

occupancy_analysis["Default_Rate"] *= 100
 
# print(occupancy_analysis.sort_values("Default_Rate", ascending=False)) 

credit_analysis = df.groupby("credit_type")["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

credit_analysis["Default_Rate"] *= 100

# print(credit_analysis.sort_values("Default_Rate", ascending=False))
# print(pd.crosstab(df["credit_type"], df["Status"]))

# print("\nEQUI sample:")
# print(df[df["credit_type"] == "EQUI"][
#     ["credit_type", "Status", "Credit_Score", "income", "loan_amount"]
# ].head(10))


print(pd.crosstab(df["credit_type"], df["Status"])) 


term_analysis = df.groupby("term")["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

term_analysis["Default_Rate"] *= 100

# print(term_analysis.sort_values("Default_Rate", ascending=False))


spread_analysis = df.groupby("Interest_rate_spread")["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

spread_analysis["Default_Rate"] *= 100

# print(spread_analysis.sort_values("Default_Rate", ascending=False).head(15))

df["Spread_Group"] = pd.cut(
    df["Interest_rate_spread"],
    bins=[-float("inf"), -0.5, 0, 0.5, 1, 2, float("inf")],
    labels=["Very Low", "Low", "Normal", "Moderate", "High", "Very High"]
)

spread_analysis = df.groupby("Spread_Group", observed=True)["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

spread_analysis["Default_Rate"] *= 100

# # print(spread_analysis)

# print("Missing Interest Rate Spread by Status:")

# print(pd.crosstab(
#     df["Status"],
#     df["Interest_rate_spread"].isna()
# ))

df["Property_Value_Group"] = pd.cut(
    df["property_value"],
    bins=[0, 100000, 200000, 300000, 500000, float("inf")],
    labels=["Very Low", "Low", "Medium", "High", "Very High"]
)

property_analysis = df.groupby(
    "Property_Value_Group", observed=True
)["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

property_analysis["Default_Rate"] *= 100

# print(property_analysis)

secured_analysis = df.groupby("Secured_by")["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

secured_analysis["Default_Rate"] *= 100

# print(secured_analysis.sort_values("Default_Rate", ascending=False))

application_analysis = df.groupby("submission_of_application")["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

application_analysis["Default_Rate"] *= 100

# print(application_analysis.sort_values("Default_Rate", ascending=False))

construction_analysis = df.groupby("construction_type")["Status"].agg(
    Total_Loans="count",
    Defaults="sum",
    Default_Rate="mean"
)

construction_analysis["Default_Rate"] *= 100

# print(construction_analysis.sort_values("Default_Rate", ascending=False))

# print(pd.crosstab(df["Secured_by"], df["construction_type"]))


numeric_columns = [
    "loan_amount",
    "property_value",
    "income",
    "Credit_Score",
    "LTV",
    "dtir1",
    "Status"
]

correlation = df[numeric_columns].corr()

# print(correlation["Status"].sort_values(ascending=False))
# print("Dataset shape:", df.shape)
# print("\nMissing values:")
# print(df.isnull().sum().sort_values(ascending=False).head(10))

missing = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": df.isnull().mean() * 100
})

# missing = missing[missing["Missing_Count"] > 0]

# print(missing.sort_values(
#     "Missing_Percentage",
#     ascending=False
# ).round(2))


df_clean = df.copy()

# Remove engineered groups that are misleading
df_clean.drop(
    columns=["Interest_Group", "Spread_Group"],
    inplace=True,
    errors="ignore"
)

# Check final dataset
print("Final dataset shape:", df_clean.shape)

print("\nDuplicate records:", df_clean.duplicated().sum())

print("\nMissing values:", df_clean.isnull().sum().sum())

df_clean.to_csv("Loan_Default_Cleaned.csv", index=False)

df_clean.to_csv("Loan_Default_Cleaned.csv", index=False)

# print("Cleaned dataset saved successfully!")

df_clean.to_csv("Loan_Default_Cleaned.csv", index=False)

print("Cleaned dataset saved successfully!")