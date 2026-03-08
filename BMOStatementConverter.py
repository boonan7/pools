import pandas as pd
import os

INPUT_FOLDER = os.path.expanduser("~/Documents/Finances/BMOStatements/input")
OUTPUT_FOLDER = os.path.expanduser("~/Documents/Finances/BMOStatements/output")

for filename in os.listdir(INPUT_FOLDER):

    if filename.endswith(".csv"):

        filepath = os.path.join(INPUT_FOLDER, filename)

        df = pd.read_csv(filepath, skiprows=2)
        print(df.columns)


        df["Transaction Date"] = pd.to_datetime(df["Transaction Date"], format="%Y%m%d")
        df["Date (MM-DD-YYYY)"] = df["Transaction Date"].dt.strftime("%m-%d-%Y")

        df["$ Amount"] = df["Transaction Amount"].apply(lambda x: f"${x:.2f}")
        df["Store / Vendor"] = df["Description"]

        df["Expense Category"] = ""
        df["Notes (Optional)"] = ""

        final_df = df[[
            "Date (MM-DD-YYYY)",
            "Store / Vendor",
            "$ Amount",
            "Expense Category",
            "Notes (Optional)"
        ]]

        output_file = os.path.join(OUTPUT_FOLDER, f"formatted_{filename}")

        final_df.to_csv(output_file, index=False)
        print("Formatted Successfully")