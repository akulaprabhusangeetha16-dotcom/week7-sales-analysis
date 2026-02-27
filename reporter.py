import pandas as pd

def export_report(data, monthly, category):
    print("\nExporting Excel Report...")

    with pd.ExcelWriter("data/reports/sales_report.xlsx") as writer:
        data.to_excel(writer, sheet_name="Raw Data", index=False)
        monthly.to_excel(writer, sheet_name="Monthly Sales")
        category.to_excel(writer, sheet_name="Category Sales")

    print("Report Saved in data/reports/ ✅")