# NEXUS — Data Visualization Dashboard

## 1. Project Overview

NEXUS is an interactive data visualization dashboard developed using Python and Streamlit. It explores online clothing shopping clickstream data through data cleaning, analysis, interactive filters, and visualizations.

The dashboard provides an organized way to explore product categories, prices, colours, and activity trends.

## 2. Dataset Information

**Dataset Name:** Clickstream Data for Online Shopping  
**Source:** UCI Machine Learning Repository  
**Original Records:** 165,474  
**Original Features:** 14  
**Time Period:** April–August 2008  

The dataset contains information about online clothing store activity, including product categories, clothing models, colours, prices, dates, and session information.

**Dataset Source:**  
https://archive.ics.uci.edu/dataset/553/clickstream+data+for+online+shopping

**License:** Creative Commons Attribution 4.0 International (CC BY 4.0).

Dataset citation:  
Clickstream Data for Online Shopping [Dataset]. (2019). UCI Machine Learning Repository. DOI: 10.24432/C5QK7X.

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit

## 4. Data Cleaning

The dataset was processed using Pandas.

The cleaning process includes:

- Loading the original CSV dataset.
- Checking and removing duplicate records.
- Handling missing values.
- Converting date information into a proper date format.
- Saving the cleaned dataset as `cleaned_data.csv`.

## 5. Dashboard Features

NEXUS includes the following interactive features:

- Date range filter
- Category selection
- Price range slider
- Colour multi-selection
- Clothing model search
- Reset filters option
- Interactive KPI overview
- Filtered dataset preview
- Filtered dataset download

All visualizations update according to the selected filters.

## 6. Visualizations

The dashboard contains ten chart types:

1. Pie Chart — Category Distribution
2. Histogram — Price Distribution
3. Line Chart — Daily Data Trend
4. Bar Chart — Category Comparison
5. Scatter Plot — Price Relationship
6. Box Plot — Price by Category
7. Heatmap — Numerical Feature Correlation
8. Area Chart — Monthly Activity
9. Count Plot — Colour Frequency
10. Violin Plot — Price Density

## 7. Project Structure

```text
dashboard_project/
│
├── data/
│   ├── e-shop clothing 2008.csv
│   └── cleaned_data.csv
│
├── notebooks/
│
├── app.py
├── charts.py
├── clean_data.py
├── filters.py
├── requirements.txt
└── README.md
```

## 8. Installation and Execution

### Step 1: Install Dependencies

Open the terminal in the project folder and run:

```bash
pip install -r requirements.txt
```

### Step 2: Run the Dashboard

Execute:

```bash
streamlit run app.py
```

### Step 3: Open the Dashboard

The dashboard will open in the browser. If it does not open automatically, use the local address displayed in the terminal.

## 9. Analysis and Insights

The dashboard allows users to explore:

- Distribution of records across clothing categories.
- Price distribution and variation.
- Daily and monthly activity patterns.
- Differences in prices across categories.
- Relationships between numerical variables.
- Frequency of clothing colours.

The interactive filters allow users to examine different subsets of the dataset and compare patterns.

## 10. Conclusion

NEXUS demonstrates how Python-based data analysis and visualization tools can transform a raw dataset into an interactive dashboard.

The project combines data cleaning, exploratory data analysis, multiple visualization techniques, and interactive filtering in a single application.

**Developed as an Exploratory Data Analysis and Data Visualization Project.**