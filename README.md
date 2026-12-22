# Petroleum Data Visualization

A Python-based Petroleum Engineering project for generating, cleaning, analyzing, and visualizing simulated oil and gas production data across multiple wells.

⸻

## 1. Project Overview

Petroleum production data contains important information used to understand well performance, monitor production trends, and compare operating behaviour between wells.

This project develops a Python workflow that:

* Generates simulated daily petroleum production data.
* Cleans and validates production records.
* Calculates well production performance indicators.
* Computes cumulative oil production.
* Produces six engineering visualization charts.
* Uses automated unit tests to verify the main functions.

Project Classification: Educational Petroleum Engineering and Python portfolio project.

Data Classification: Synthetic/simulated data, not actual field measurements.

## 2. Project Objectives

The main objectives are to:

1. Develop a reproducible petroleum production dataset.
2. Apply data validation and cleaning techniques.
3. Calculate oil, gas, and water production indicators.
4. Compare the performance of multiple wells.
5. Visualize production trends using Python.
6. Demonstrate software testing and structured project development.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations and simulated data generation |
| Matplotlib | Production data visualization |
| unittest | Automated testing |
| Git and GitHub | Version control and project hosting |
| Google Colab | Development and execution environment |

## 4. Project Architecture

```text
petroleum-data-visualization/
│
├── data/
│   ├── raw/
│   │   └── petroleum_production.csv
│   │
│   └── processed/
│       ├── cleaned_production.csv
│       ├── well_performance_summary.csv
│       └── cumulative_oil_production.csv
│
├── src/
│   ├── dataset_generator.py
│   ├── data_cleaning.py
│   ├── production_analysis.py
│   └── visualization.py
│
├── tests/
│   ├── test_dataset_generator.py
│   ├── test_data_cleaning.py
│   ├── test_production_analysis.py
│   └── test_visualization.py
│
├── reports/
│       └── figures/
│           ├── oil_production_trend.png
│       ├── gas_production_trend.png
│       ├── water_production_trend.png
│       ├── cumulative_oil_production.png
│       ├── water_cut_trend.png
│       └── average_oil_rate_comparison.png
│
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```
Generated datasets and charts are created when the relevant scripts are executed. The data/ and reports/ directories may therefore be empty before running the project.

## 5. Dataset Description

The dataset contains simulated daily production records for five wells over 30 days.

Wells Included

* TAURA-01
* TAURA-02
* KANO-01
* KANO-02
* BUK-01

Dataset Size: 150 records and 7 columns.

Dataset Variables

| Column | Description | Unit |
|---|---|---|
| date | Production record date | Date |
| well_name | Well identification | — |
| oil_rate | Daily oil production rate | STB/day |
| gas_rate | Daily gas production rate | MSCF/day |
| water_rate | Daily water production rate | STB/day |
| flowing_pressure | Flowing pressure | psi |
| water_cut | Water fraction of total liquid production | % |

The dataset generator uses a fixed random seed by default to support reproducible results.
**Simulation constraint:** The dataset generator applies a minimum flowing-pressure floor of 100 psi. This is an artificial constraint for synthetic data generation, not a validated reservoir or field operating limit.


## 6. Engineering Calculations

6.1 Water Cut

Water cut represents the proportion of water in total liquid production.

$$
WC(\%) = \frac{Q_w}{Q_o+Q_w}\times100
$$

Where:

* (Q_w) = Water production rate.
* (Q_o) = Oil production rate.

6.2 Total Liquid Production

$$
Q_L = Q_o + Q_w
$$

Where:

* (Q_L) = Total liquid production rate.
* (Q_o) = Oil production rate.
* (Q_w) = Water production rate.

6.3 Gas-Oil Ratio (GOR)

GOR is calculated using total gas production divided by total oil production.

$$
GOR = \frac{G_p}{N_p}
$$

Where:

* (G_p) = Total gas production.
* (N_p) = Total oil production.

Unit: MSCF/STB.

6.4 Average Production Rate

$$
Q_{\text{avg}} = \frac{\sum_{i=1}^{n} Q_i}{n}
$$

Where:

* (Q_i) = Recorded production rate.
* (n) = Number of production records.

6.5 Cumulative Oil Production

Cumulative oil production is calculated by adding daily oil production across successive records for each well.

$$
N_p = \sum_{i=1}^{n} Q_{o,i}\Delta t_i
$$

Where:

* (N_p) = Cumulative oil production.
* (Q_{o,i}) = Oil production rate for record (i).
* (\Delta t_i) = Production time represented by the record.

Implementation assumption: Each record represents one full production day. Therefore, the implementation calculates cumulative oil using a running sum of daily oil rates.

## 7. Data Cleaning and Validation

The data-cleaning module performs the following operations:

* Checks for required columns.
* Converts production dates into datetime format.
* Removes records with missing dates or well names.
* Converts numerical fields into numeric data types.
* Removes records with missing or invalid numerical values.
* Removes negative production rates.
* Removes records with non-positive flowing pressure.
* Recalculates water cut from oil and water rates.
* Removes duplicate well/date records.
* Sorts records by well and date.

Data Quality Report

The data quality report records:

* Original number of records.
* Number of cleaned records.
* Number of removed records.
* Missing values after cleaning.
* Remaining duplicate records.

## 8. Production Analysis

The production analysis module calculates performance indicators for each well, including:

* Total oil production.
* Total gas production.
* Total water production.
* Average oil production rate.
* Average gas production rate.
* Average water production rate.
* Gas-oil ratio.
* Water cut.
* Average flowing pressure.
* Number of production records.

It also generates cumulative oil production for each well.

## 9. Production Visualizations

The visualization module generates six engineering charts.

| No. | Visualization | Purpose |
|---|---|---|
| 1 | Daily Oil Production Trends | Compares daily oil production rates across the five wells |
| 2 | Daily Gas Production Trends | Compares daily gas production rates |
| 3 | Daily Water Production Trends | Displays daily water production behaviour |
| 4 | Cumulative Oil Production | Compares cumulative oil production between wells |
| 5 | Daily Water Cut Trends | Displays changes in water cut over time |
| 6 | Average Oil Production Rate by Well | Compares average oil production rates |

All charts include appropriate titles, engineering units, axis labels, and legends where applicable.

### Chart Previews

### 1. Daily Oil Production Trends

![Daily Oil Production Trends](reports/figures/oil_production_trend.png)

### 2. Daily Gas Production Trends

![Daily Gas Production Trends](reports/figures/gas_production_trend.png)

### 3. Daily Water Production Trends

![Daily Water Production Trends](reports/figures/water_production_trend.png)

### 4. Cumulative Oil Production

![Cumulative Oil Production](reports/figures/cumulative_oil_production.png)

### 5. Daily Water Cut Trends

![Daily Water Cut Trends](reports/figures/water_cut_trend.png)

### 6. Average Oil Production Rate by Well

![Average Oil Production Rate by Well](reports/figures/average_oil_rate_comparison.png)

### Generated Chart Directory

reports/figures/

The visualization module automatically creates this directory when generating charts.

## 10. Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/Ibrahim26169658/petroleum-data-visualization.git
```

### Step 2: Enter the Project Directory

```bash
cd petroleum-data-visualization
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## 11. Running the Project

Execute the modules in the following order from the project root directory.

### Step 1: Generate the Raw Dataset

```bash
python src/dataset_generator.py
```

### Step 2: Clean and Validate the Dataset

```bash
python src/data_cleaning.py
```

### Step 3: Analyze Production Performance

```bash
python src/production_analysis.py
```

### Step 4: Generate Visualization Charts

```bash
python src/visualization.py
```

The generated datasets are saved under data/, while the six visualization charts are saved under reports/figures/.

## 12. Automated Testing

The project uses Python’s built-in unittest framework.

### Run All Tests

```bash
python -m unittest discover -s tests -v
```

### Test Results

| Test Module | Tests Passed |
|---|---:|
| Dataset Generator | 24 |
| Data Cleaning | 21 |
| Production Analysis | 26 |
| Visualization | 18 |
| **Total** | **89** |

Combined test verification: 89 passed, 0 failed, 0 errors. All four test modules passed together in 8.406 seconds.

The tests cover:

* Data generation and reproducibility.
* Input validation.
* Data cleaning and quality reporting.
* Production calculations.
* Cumulative oil calculations.
* Visualization input preparation.
* Chart generation and file creation.

## 13. Limitations

* The dataset is simulated and does not represent actual field production measurements.
* The project is intended for educational and analytical demonstration.
* Cumulative oil calculations assume one full production day per record.
* The project does not include real-time production monitoring.
* The calculations and outputs are not certified for operational engineering decisions.

## 14. Future Improvements

Potential future development includes:

* Integration of real petroleum production datasets.
* Interactive production dashboards.
* Production forecasting using machine learning.
* Anomaly detection in production data.
* Decline curve analysis.
* Database integration.
* Automated engineering reporting.
* AI-assisted production data interpretation.

## 15. Author

**Ibrahim Adnan Aminu**

Petroleum Engineering

Bayero University Kano, Nigeria

**Technical Focus:** Petroleum Engineering, Python Programming, Data Analytics, and AI Engineering.

## 16. Conclusion

This project demonstrates how Python can support petroleum engineering data workflows through synthetic dataset generation, data cleaning, production performance analysis, visualization, and automated software testing.

It provides a foundation for more advanced petroleum data analytics and AI-driven engineering applications.

⸻

Disclaimer

This project is an educational software prototype. Its synthetic data and calculations should not be used as a substitute for validated field data, engineering review, or operational decision-making.

<!-- BEGIN KADAB PROJECT INVENTORY -->

## Complete Project Manual

The full 21-chapter project documentation is available here:

[Read the KADAB Project 02 Complete Manual](KADAB_PROJECT_02_COMPLETE_MANUAL.md)

The manual covers project architecture, installation,
execution, data generation, cleaning, analysis, formulas,
visualization, testing, verification, and limitations.

## Current Project File Inventory

```text
petroleum-data-visualization-main/
├── data
│   ├── processed
│   │   ├── cleaned_production.csv
│   │   ├── cumulative_oil_production.csv
│   │   └── well_performance_summary.csv
│   └── raw
│       └── petroleum_production.csv
├── reports
│   ├── figures
│   │   ├── average_oil_rate_comparison.png
│   │   ├── cumulative_oil_production.png
│   │   ├── gas_production_trend.png
│   │   ├── oil_production_trend.png
│   │   ├── water_cut_trend.png
│   │   └── water_production_trend.png
│   ├── average_oil_rate_comparison.png
│   ├── cumulative_oil_production.png
│   ├── figures.
│   ├── gas_production_trend.png
│   ├── oil_production_trend.png
│   ├── water_cut_trend.png
│   └── water_production_trend.png
├── src
│   ├── data_cleaning.py
│   ├── dataset_generator.py
│   ├── production_analysis.py
│   └── visualization.py
├── tests
│   ├── __init__.py
│   ├── test_data_cleaning.py
│   ├── test_dataset_generator.py
│   ├── test_production_analysis.py
│   └── test_visualization.py
├── .gitignore
├── KADAB_PROJECT_02_COMPLETE_MANUAL.md
├── LICENSE
├── README.md
└── requirements.txt
```

This inventory is generated from the current project directory.

<!-- END KADAB PROJECT INVENTORY -->
