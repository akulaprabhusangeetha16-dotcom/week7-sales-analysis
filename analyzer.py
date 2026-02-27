import pandas as pd
import matplotlib.pyplot as plt


class SalesAnalyzer:

    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None

    # 1️⃣ Load Data
    def load_data(self):
        self.data = pd.read_csv(self.file_path)
        print("Data Loaded Successfully ✅")

    # 2️⃣ Clean Data
    def clean_data(self):
        self.data.dropna(inplace=True)
        print("Data Cleaned ✅")

    # 3️⃣ Basic Statistics
    def basic_analysis(self):
        print("\nBasic Statistics:")
        print(self.data.describe())

    # 4️⃣ Monthly Sales Trend (Line Chart)
    def monthly_trend(self):
        print("\nMonthly Sales Trend:")
        monthly_sales = self.data.groupby("Month")["Sales"].sum()
        print(monthly_sales)

        monthly_sales.plot(kind="line", marker="o")
        plt.title("Monthly Sales Trend")
        plt.xlabel("Month")
        plt.ylabel("Sales")
        plt.grid(True)
        plt.show()

    # 5️⃣ Category Analysis (Bar Chart)
    def category_analysis(self):
        print("\nCategory-wise Sales:")
        category_sales = self.data.groupby("Category")["Sales"].sum()
        print(category_sales)

        category_sales.plot(kind="bar")
        plt.title("Category-wise Sales")
        plt.xlabel("Category")
        plt.ylabel("Sales")
        plt.xticks(rotation=45)
        plt.show()

    # 6️⃣ Export to Excel Report
    def export_report(self):
        print("\nExporting Excel Report...")

        monthly_sales = self.data.groupby("Month")["Sales"].sum()
        category_sales = self.data.groupby("Category")["Sales"].sum()

        with pd.ExcelWriter("sales_report.xlsx") as writer:
            self.data.to_excel(writer, sheet_name="Raw Data", index=False)
            monthly_sales.to_excel(writer, sheet_name="Monthly Sales")
            category_sales.to_excel(writer, sheet_name="Category Sales")

        print("Excel Report Generated Successfully ")
