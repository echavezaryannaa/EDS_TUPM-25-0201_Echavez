
# ENV-01: Thermal Inversion & CO Trapping

## Engineering Data Systems Pipeline

**ENV-01: Thermal Inversion & CO Trapping** is a Python-based Engineering Data Systems (EDS) project that investigates atmospheric pollutant accumulation and potential thermal inversion behavior across selected Asian countries using a global air quality dataset.

The system automates environmental data processing through a modular engineering pipeline that performs dataset cleaning, climate-based classification, pollutant trapping computation, statistical analytics, comparative environmental analysis, correlation analysis, visualization generation, GIF animation production, and dataset exportation.

The project demonstrates production-style engineering data processing using Python, emphasizing automated analytics, defensive programming, scientific visualization, and environmental interpretation.

---

# Project Objectives

The primary objectives of this project are:

* Analyze air pollution conditions across Asian countries
* Investigate potential thermal inversion and pollutant trapping behavior
* Compare Tropical and Temperate climate regions
* Develop a custom atmospheric **Trapping Index**
* Perform descriptive statistical analysis
* Conduct correlation analysis among environmental variables
* Compare climate groups using pollutant indicators
* Detect statistical outliers
* Generate scientific visualizations and animated environmental trends
* Demonstrate a modular Engineering Data Systems pipeline architecture

---

# System Architecture

The pipeline follows a sequential engineering workflow:

```text
Raw CSV Dataset Ingestion
            ↓
Pandas Data Cleaning and Filtering
            ↓
Climate Group Classification
            ↓
Trapping Index Computation
            ↓
NumPy Statistical Analytics
            ↓
Correlation and Comparative Analysis
            ↓
Matplotlib / Seaborn Visualization
            ↓
Animated GIF Environmental Trends
```

---

# Dataset Description

The dataset contains global air quality observations collected from multiple countries and cities.

The study focuses exclusively on Asian countries and utilizes the following primary environmental variables:

| Variable        | Description                   |
| --------------- | ----------------------------- |
| AQI Value       | Overall Air Quality Index     |
| AQI Category    | Air quality classification    |
| CO AQI Value    | Carbon Monoxide AQI           |
| NO2 AQI Value   | Nitrogen Dioxide AQI          |
| Ozone AQI Value | Ozone concentration index     |
| PM2.5 AQI Value | Fine particulate matter index |
| Country         | Observation country           |
| City            | Observation city              |

---

# Unique Filter Logic

## 1. Asian Country Filtering

The pipeline isolates observations originating from selected Asian countries to focus analysis on regions experiencing substantial urbanization, industrial emissions, and atmospheric pollution concerns.

Examples include:

* China
* India
* Philippines
* Indonesia
* Japan
* Thailand
* Malaysia
* Pakistan
* Turkey
* Viet Nam
* Republic of Korea
* Singapore
* Saudi Arabia
* United Arab Emirates
* and other Asian nations

This geographic filtering ensures analytical consistency and regional relevance.

---

## 2. Climate Group Classification

Countries are classified into two environmental groups:

### Tropical Climate Group

Examples:

* Philippines
* Indonesia
* Thailand
* Malaysia
* Singapore
* Viet Nam
* Cambodia
* Myanmar
* Sri Lanka
* Bangladesh
* India

### Temperate Climate Group

Examples:

* China
* Japan
* Mongolia
* Turkey
* Kazakhstan
* Republic of Korea
* Jordan
* Lebanon
* Saudi Arabia
* United Arab Emirates

This classification enables comparative environmental analysis between different climatic conditions.

---

## 3. Trapping Index Engineering

The project introduces a custom environmental indicator:

```text
Trapping Index = CO AQI Value / NO2 AQI Value
```

### Engineering Basis

Carbon monoxide generally persists longer in the atmosphere, whereas nitrogen dioxide undergoes faster chemical transformation and dispersion.

A higher ratio may indicate:

* Reduced atmospheric mixing
* Pollutant accumulation
* Atmospheric stagnation
* Potential thermal inversion-like conditions

The Trapping Index serves as a proxy measure for evaluating pollutant retention behavior within the atmosphere.

---

## 4. Severity Flagging

Observations are automatically classified into severity groups.

### Positive Trapping Occurrence

* Hazardous
* Very Unhealthy
* Unhealthy

### Baseline

* Moderate
* Good
* Satisfactory air quality conditions

This classification supports environmental risk assessment and visualization.

---

# Data Cleaning Procedures

The cleaning stage applies several automated preprocessing operations:

### Duplicate Removal

Exact duplicate records are removed using:

```python
drop_duplicates()
```

to prevent repeated observations from biasing statistical results.

### Numeric Conversion

Environmental variables are converted to numeric data types using:

```python
pd.to_numeric(errors="coerce")
```

Invalid entries are transformed into NaN values.

### Missing Value Imputation

Missing numerical values are replaced using the median of each variable.

Median imputation was selected because environmental pollutant data commonly contain extreme values and skewed distributions.

### Corrupted Record Removal

Records containing missing values in critical variables:

* AQI Value
* CO AQI Value
* NO2 AQI Value

are removed to maintain analytical integrity.

---

# Statistical Analysis

The pipeline computes descriptive statistics for:

* AQI Value
* CO AQI Value
* NO2 AQI Value
* Trapping Index

Metrics calculated include:

✔ Mean
✔ Median
✔ Standard Deviation
✔ Variance
✔ Skewness

Results are automatically exported to:

```text
outputs/statistics.csv
```

---

# Correlation Analysis

The system evaluates relationships among:

* AQI Value
* CO AQI Value
* NO2 AQI Value
* Trapping Index

using Pearson correlation coefficients.

The resulting correlation matrix is visualized through a heatmap and used to identify pollutant interaction patterns.

---

# Comparative Analysis

Comparative environmental analysis is performed between:

* Tropical Regions
* Temperate Regions

The following variables are compared:

* AQI Value
* CO AQI Value
* NO2 AQI Value
* Trapping Index

Mean values for each climate group are exported to:

```text
outputs/comparative_analysis.csv
```

---

# Outlier Detection

Outliers are identified using the Interquartile Range (IQR) method:

```text
Q1 − 1.5(IQR)
Q3 + 1.5(IQR)
```

Extreme Trapping Index observations are exported to:

```text
outputs/outliers_detected.csv
```

---

# Visualization Features

## Static Visualizations

The system automatically generates:

### Histogram

Distribution of Trapping Index values.

### Boxplot

Comparison of Trapping Index across climate groups.

### Scatter Plot

Relationship between:

```text
CO AQI Value vs AQI Value
```

### Correlation Heatmap

Visualization of Pearson correlation coefficients among variables.

Generated outputs:

```text
histogram_trapping_index.png
boxplot_climate_group.png
scatter_co_vs_aqi.png
heatmap_correlation.png
```

---

# Animated Environmental Visualizations

The pipeline generates animated GIF simulations showing environmental trends.

### GIF 1 — CO vs AQI Progression

Visualizes the gradual accumulation of observations between:

```text
CO AQI Value
vs
AQI Value
```

The animation illustrates how increasing carbon monoxide concentrations correspond with deteriorating air quality conditions.

Output:

```text
animated_co_vs_aqi.gif
```

---

### GIF 2 — NO₂ vs Trapping Index Progression

Visualizes the relationship between:

```text
NO2 AQI Value
vs
Trapping Index
```

The animation demonstrates how pollutant retention intensity evolves throughout the dataset and highlights potential atmospheric stagnation behavior.

Output:

```text
animated_no2_vs_trapping.gif
```

---

# Libraries Used

| Library    | Purpose                          |
| ---------- | -------------------------------- |
| pandas     | Data ingestion and preprocessing |
| numpy      | Numerical computation            |
| matplotlib | Scientific plotting              |
| seaborn    | Statistical visualization        |
| scipy      | Statistical metrics and skewness |
| imageio    | GIF animation generation         |
| os         | File and directory management    |

---

# Project Structure

```text
EDS_TUPM-25-0201_Echavez/

│
├── main.py
├── README.md
├── requirements.txt
│
├── data/
│   ├── dataset_original.csv
│   └── dataset_cleaned.csv
│
├── outputs/
│   ├── statistics.csv
│   ├── comparative_analysis.csv
│   ├── outliers_detected.csv
│   ├── final_filtered_dataset.csv
│   │
│   ├── histogram_trapping_index.png
│   ├── boxplot_climate_group.png
│   ├── scatter_co_vs_aqi.png
│   ├── heatmap_correlation.png
│   │
│   ├── animated_co_vs_aqi.gif
│   └── animated_no2_vs_trapping.gif
```

---

# Author

Research Project: ENV-01 – Thermal Inversion & CO Trapping
Institution: Technological University of the Philippines – Manila
Student: TUPM-25-0201 Echavez

This project demonstrates the application of data engineering, statistical computing, environmental analytics, and scientific visualization for investigating atmospheric pollutant trapping behavior and potential thermal inversion conditions across Asian regions.
