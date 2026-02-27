from sales_analyzer import (
    load_data,
    clean_data,
    basic_analysis,
    kpi_metrics,
    monthly_sales,
    category_sales,
    plot_monthly_sales,
    plot_category_sales,
    export_report,
)


def main():
    file_path = "data/raw/sales_data.csv"

    data = load_data(file_path)
    data = clean_data(data)

    basic_analysis(data)
    kpi_metrics(data)

    monthly = monthly_sales(data)
    category = category_sales(data)

    plot_monthly_sales(monthly)
    plot_category_sales(category)

    export_report(data, monthly, category)


if __name__ == "__main__":
    main()