import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")


def create_charts(df):

    # 1. Pie Chart
    fig, ax = plt.subplots()
    df["colour"].value_counts().head(8).plot.pie(
        autopct="%1.1f%%", ax=ax
    )
    ax.set_title("Top Clothing Colours")
    ax.set_ylabel("")
    plt.show()

    # 2. Histogram
    fig, ax = plt.subplots()
    sns.histplot(df["price"], bins=20, ax=ax)
    ax.set_title("Price Distribution")
    ax.set_xlabel("Price")
    plt.show()

    # 3. Line Chart
    fig, ax = plt.subplots()
    df.groupby("date")["price"].mean().plot(ax=ax)
    ax.set_title("Average Price Over Time")
    ax.set_xlabel("Date")
    plt.show()

    # 4. Bar Chart
    fig, ax = plt.subplots()
    df.groupby("page 1 (main category)")["price"].mean().plot.bar(ax=ax)
    ax.set_title("Average Price by Category")
    ax.set_ylabel("Average Price")
    plt.show()

    # 5. Scatter Plot
    fig, ax = plt.subplots()
    sns.scatterplot(data=df.sample(min(2000, len(df))),
                    x="price", y="order", ax=ax)
    ax.set_title("Price vs Order")
    plt.show()

    # 6. Box Plot
    fig, ax = plt.subplots()
    sns.boxplot(data=df, x="page 1 (main category)",
                y="price", ax=ax)
    ax.set_title("Price Distribution by Category")
    plt.show()

    # 7. Heatmap
    fig, ax = plt.subplots()
    sns.heatmap(df.select_dtypes("number").corr(),
                annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Correlation Heatmap")
    plt.show()

    # 8. Area Chart
    fig, ax = plt.subplots()
    df.groupby("date")["price"].sum().plot.area(ax=ax)
    ax.set_title("Daily Price Total")
    ax.set_xlabel("Date")
    plt.show()

    # 9. Count Plot
    fig, ax = plt.subplots()
    sns.countplot(data=df, x="page 1 (main category)", ax=ax)
    ax.set_title("Products by Category")
    plt.show()

    # 10. Violin Plot
    fig, ax = plt.subplots()
    sns.violinplot(data=df, x="page 1 (main category)",
                   y="price", ax=ax)
    ax.set_title("Price Distribution by Category")
    plt.show()