import matplotlib.pyplot as plt


def plot_monthly_sales(monthly):
    monthly.plot(kind="line", marker="o")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.grid(True)
    plt.show()


def plot_category_sales(category):
    category.plot(kind="bar")
    plt.title("Category-wise Sales")
    plt.xlabel("Category")
    plt.ylabel("Sales")
    plt.xticks(rotation=45)
    plt.show()