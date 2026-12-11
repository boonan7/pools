import pandas as pd
import os

INPUT_FOLDER = os.path.expanduser("~/Documents/Finances/BMOStatements/input")
OUTPUT_FOLDER = os.path.expanduser("~/Documents/Finances/BMOStatements/output")


for filename in os.listdir(INPUT_FOLDER):

    if filename.endswith(".csv"):

        filepath = os.path.join(INPUT_FOLDER, filename)
        print(f"\nProcessing {filename}")

        # Try reading file while skipping potential metadata rows
        df = pd.read_csv(filepath, skiprows=2)

        # Remove completely empty rows
        df = df.dropna(how="all")

        # Clean column names
        df.columns = df.columns.str.strip()

        print("Detected columns:", list(df.columns))

        # -------- CREDIT CARD FORMAT --------
        if "Transaction Date" in df.columns:

            print("Detected Credit Card Statement")

            date_col = "Transaction Date"
            amount_col = "Transaction Amount"
            desc_col = "Description"


        # -------- CHEQUING FORMAT --------
        elif "Date Posted" in df.columns:

            print("Detected Chequing Statement")

            date_col = "Date Posted"
            amount_col = "Transaction Amount"
            desc_col = "Description"


        else:
            print("Unknown format, skipping file")
            continue


        # Convert date
        df[date_col] = pd.to_datetime(df[date_col], format="%Y%m%d")
        df["Date (MM-DD-YYYY)"] = df[date_col].dt.strftime("%m-%d-%Y")

        # Format amount
        df["$ Amount"] = df[amount_col].astype(float).apply(lambda x: f"${abs(x):.2f}")

        # Vendor column
        df["Store / Vendor"] = df[desc_col]

        # Add empty columns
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