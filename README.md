# 🦠 COVID-19 Data Warehouse & Analytics Dashboard

A comprehensive **COVID-19 Data Warehouse and Interactive Analytics Dashboard** built using **Python, MySQL, Streamlit, Pandas, and Plotly**. The project processes WHO COVID-19 global data through an ETL pipeline and provides interactive visual analytics for understanding COVID-19 cases, deaths, countries, and WHO regions.

## 🚀 Live Dashboard

🌐 **Streamlit App:**
https://covid-19-data-warehouse-anqjmgwakwg45uewwdapgw.streamlit.app/

---

## 📌 Project Overview

The **COVID-19 Data Warehouse** project is designed to collect, clean, transform, store, and analyze global COVID-19 data.

The project follows a complete **ETL (Extract, Transform, Load)** workflow:

```text
WHO COVID-19 Dataset
        ↓
   Data Extraction
        ↓
 Data Cleaning & Transformation
        ↓
      MySQL
   Data Warehouse
        ↓
   Data Analysis
        ↓
 Streamlit Dashboard
```

---

## 🎯 Objectives

* Collect global COVID-19 data from the WHO dataset
* Perform data cleaning and transformation
* Build a structured relational data warehouse
* Store COVID-19 data using dimensional modeling
* Analyze global cases and deaths
* Compare countries and WHO regions
* Provide interactive filtering and visualization
* Develop a user-friendly analytics dashboard
* Enable filtered data download

---

## 🛠️ Technologies Used

| Technology   | Purpose                    |
| ------------ | -------------------------- |
| 🐍 Python    | ETL & Data Processing      |
| 🐼 Pandas    | Data Cleaning & Analysis   |
| 🗄️ MySQL    | Data Warehouse             |
| 📊 Plotly    | Interactive Visualizations |
| 🌐 Streamlit | Web Dashboard              |
| 📁 CSV       | Source Dataset             |
| 🔄 ETL       | Extract, Transform & Load  |

---

## 📊 Dashboard Features

### 📈 Global COVID-19 Overview

The dashboard provides key performance indicators including:

* Total Confirmed Cases
* Total Deaths
* Countries Covered
* Total New Cases

### 📅 Interactive Filters

Users can filter the dashboard by:

* Year
* WHO Region
* Country

### 📈 COVID-19 Trends

Interactive visualizations include:

* Daily New Cases Trend
* Daily Death Trend
* Monthly Cases Analysis
* Monthly Death Analysis

### 🏆 Country Analysis

The dashboard provides:

* Top 10 Countries by COVID-19 Cases
* Top 10 Countries by COVID-19 Deaths

### 🌍 WHO Region Analysis

Visual analysis of:

* COVID-19 Cases by WHO Region
* COVID-19 Deaths by WHO Region
* WHO Region Summary

### 🔎 Data Explorer

Users can explore filtered COVID-19 records directly inside the dashboard.

### ⬇️ Data Download

Filtered COVID-19 data can be downloaded as a CSV file.

---

## 🗄️ Data Warehouse Design

The local MySQL data warehouse follows a dimensional structure consisting of:

### Dimension Tables

* `dim_date`
* `dim_country`

### Fact Table

* `fact_covid`

The fact table contains COVID-19 measurements such as:

* New Cases
* Cumulative Cases
* New Deaths
* Cumulative Deaths

This structure supports efficient analytical queries and reporting.

---

## 🔄 ETL Pipeline

The ETL process consists of three major stages:

### 1. Extract

The WHO COVID-19 global dataset is loaded from CSV.

### 2. Transform

Data is:

* Cleaned
* Converted to appropriate data types
* Date attributes are generated
* Missing values are handled
* Country and WHO region information is standardized

### 3. Load

The transformed data is loaded into the MySQL data warehouse using:

* Date Dimension
* Country Dimension
* COVID Fact Table

---

## 📁 Project Structure

```text
COVID-19-Data-Warehouse/
│
├── app.py
├── etl.py
├── requirements.txt
│
├── data/
│   └── WHO-COVID-19-global-daily-data.csv
│
└── database/
    └── SQL database scripts
```

---

## ▶️ Run the Project Locally

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project

```bash
cd COVID-19-Data-Warehouse
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Streamlit

```bash
streamlit run app.py
```

The dashboard will open in your browser.

---

## 📦 Requirements

```text
streamlit
pandas
plotly
```

For the local ETL/Data Warehouse environment, MySQL connectivity can additionally be configured with:

```text
mysql-connector-python
```

---

## 📊 Dataset

**Source:** World Health Organization (WHO)

Dataset:

`WHO-COVID-19-global-daily-data.csv`

The dataset contains daily COVID-19 information including:

* Date
* Country
* Country Code
* WHO Region
* New Cases
* Cumulative Cases
* New Deaths
* Cumulative Deaths

---

## 🌐 Deployment

The interactive dashboard is deployed using **Streamlit Community Cloud**.

### Live Application

👉 https://covid-19-data-warehouse-anqjmgwakwg45uewwdapgw.streamlit.app/

---

## 🔐 Deployment Architecture

For the deployed dashboard, the application uses the WHO CSV dataset directly so that it can run independently on Streamlit Cloud.

```text
WHO COVID-19 CSV
       ↓
     Pandas
       ↓
 Data Processing
       ↓
    Streamlit
       ↓
 Plotly Dashboard
       ↓
      User
```

The MySQL database is used for the local **Data Warehouse / ETL implementation**, while the deployed dashboard uses the dataset directly for cloud accessibility.

---

## 🎓 Academic Relevance

This project demonstrates practical implementation of:

* Data Warehousing
* ETL Pipeline
* Dimensional Modeling
* Relational Databases
* Data Cleaning
* Exploratory Data Analysis
* Data Visualization
* Business Intelligence
* Interactive Dashboard Development
* Cloud Deployment

---

## 👨‍💻 Project

**COVID-19 Data Warehouse & Analytics Dashboard**

Built with ❤️ using **Python, MySQL, Pandas, Plotly and Streamlit**.
