# Petroleum Data Visualization

A Python-based Petroleum Engineering project for generating, cleaning, analyzing, and visualizing simulated oil and gas production data across multiple wells.

---

## 1. Project Overview

This project develops a reproducible Python workflow that:

- Generates simulated daily petroleum production data.
- Cleans and validates production records.
- Calculates well production performance indicators.
- Computes cumulative oil production.
- Produces six engineering visualization charts.
- Uses automated unit tests to verify the main functions.

**Project Classification:** Educational Petroleum Engineering and Python portfolio project.

**Data Classification:** Synthetic/simulated data, not actual field measurements.

## 2. Project Objectives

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
│   ├── __init__.py
│   ├── test_dataset_generator.py
│   ├── test_data_cleaning.py
│   ├── test_production_analysis.py
│   └── test_visualization.py
│
├── reports/
│   └── figures/
│       ├── oil_production_trend.png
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

Generated datasets and charts are created when the relevant scripts are executed. Generated outputs may also be included in the repository.

## 5. Dataset Description

The dataset contains simulated daily production records for five wells over 30 days.

**Wells included:**

- TAURA-01
- TAURA-02
- KANO-01
- KANO-02
- BUK-01

**Dataset size:** 150 records and 7 columns.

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

**Simulation constraint:** The generator applies a minimum flowing-pressure floor of 100 psi. This is an artificial constraint for synthetic data generation, not a validated reservoir or field operating limit.

## 6. Engineering Calculations

This section explains the equations, variables, units, and assumptions used by the project.

### 6.1 Water Cut

Water cut is the percentage of total liquid production that is water.

**Equation:**

$$
WC(\%) =
\frac{Q_w}{Q_o+Q_w}\times100
$$

Where:

- \(WC\) = Water cut (%).
- \(Q_w\) = Water production rate (STB/day).
- \(Q_o\) = Oil production rate (STB/day).

**Example:**

If oil production is 80 STB/day and water production is 20 STB/day:

$$
WC = \frac{20}{80+20}\times100
$$

$$
\boxed{WC = 20\%}
$$

When total liquid production is zero, the implementation assigns water cut a value of zero.

### 6.2 Total Liquid Production Rate

Total liquid production is the sum of oil and water production rates.

**Equation:**

$$
Q_L = Q_o + Q_w
$$

Where:

- \(Q_L\) = Total liquid production rate (STB/day).
- \(Q_o\) = Oil production rate (STB/day).
- \(Q_w\) = Water production rate (STB/day).

**Example:**

$$
Q_L = 80 + 20
$$

$$
\boxed{Q_L = 100\ STB/day}
$$

### 6.3 Gas-Oil Ratio (GOR)

The project calculates GOR using the sum of recorded gas rates divided by the sum of recorded oil rates for each well.

**Equation:**

$$
GOR =
\frac{\sum_{i=1}^{n}G_i}
{\sum_{i=1}^{n}Q_{o,i}}
$$

Where:

- \(G_i\) = Recorded gas production rate (MSCF/day).
- \(Q_{o,i}\) = Recorded oil production rate (STB/day).
- \(n\) = Number of production records.

**Unit:**

$$
\boxed{GOR = MSCF/STB}
$$

This aggregate ratio assumes consistent daily recording intervals. It is not a separately measured instantaneous GOR.

### 6.4 Average Production Rate

The arithmetic average of recorded production rates is calculated as:

**Equation:**

$$
Q_{\text{avg}} =
\frac{\sum_{i=1}^{n}Q_i}{n}
$$

Where:

- \(Q_{\text{avg}}\) = Average production rate.
- \(Q_i\) = Recorded production rate.
- \(n\) = Number of production records.

For oil production, the resulting unit is STB/day.

### 6.5 Cumulative Oil Production

Cumulative oil production represents the total oil produced over time.

The general time-based equation is:

$$
N_p =
\sum_{i=1}^{n}Q_{o,i}\Delta t_i
$$

Where:

- \(N_p\) = Cumulative oil production (STB).
- \(Q_{o,i}\) = Oil production rate for record \(i\) (STB/day).
- \(\Delta t_i\) = Production time represented by record \(i\) (days).

**Implementation used in this project:**

Each record is assumed to represent one full production day.

Therefore:

$$
\Delta t_i = 1\ day
$$

The implemented calculation is:

$$
N_{p,n} =
\sum_{i=1}^{n}Q_{o,i}
$$

The Python implementation uses a grouped cumulative sum of `oil_rate`, separately for each well.

**Example:**

| Day | Oil Rate (STB/day) | Cumulative Oil (STB) |
|---|---:|---:|
| 1 | 100 | 100 |
| 2 | 90 | 190 |
| 3 | 80 | 270 |

Thus:

$$
N_p = 100 + 90 + 80
$$

$$
\boxed{N_p = 270\ STB}
$$

**Important assumption:** The implementation does not multiply rates by actual elapsed time calculated from date differences. It assumes one full production day per record. Missing production days, partial production days, and variable recording intervals are not time-weighted.

## 7. Data Cleaning and Validation

The data-cleaning module:

- Checks for required columns.
- Converts production dates into datetime format.
- Removes records with missing dates or well names.
- Converts numerical fields into numeric data types.
- Removes missing and non-finite numerical values.
- Removes negative production rates.
- Removes records with non-positive flowing pressure.
- Recalculates water cut from oil and water rates.
- Removes duplicate well/date records, keeping the last record.
- Sorts records by well and date.

### Data Quality Report

The report records:

- Original number of records.
- Number of cleaned records.
- Number of removed records.
- Missing values after cleaning.
- Remaining duplicate records.

## 8. Production Analysis

The production analysis module calculates:

- Total oil production.
- Total gas production.
- Total water production.
- Average oil production rate.
- Average gas production rate.
- Average water production rate.
- Gas-oil ratio.
- Water cut.
- Average flowing pressure.
- Number of production records.

It also generates cumulative oil production for each well using the one-day-per-record assumption.

## 9. Production Visualizations

The visualization module generates six engineering charts.

| No. | Visualization | Purpose |
|---|---|---|
| 1 | Daily Oil Production Trends | Compares daily oil production rates across five wells |
| 2 | Daily Gas Production Trends | Compares daily gas production rates |
| 3 | Daily Water Production Trends | Displays daily water production behaviour |
| 4 | Cumulative Oil Production | Compares cumulative oil production between wells |
| 5 | Daily Water Cut Trends | Displays changes in water cut over time |
| 6 | Average Oil Production Rate by Well | Compares average oil production rates |

### Chart Previews

**1. Daily Oil Production Trends**

![Oil Production](reports/figures/oil_production_trend.png)

**2. Daily Gas Production Trends**

![Gas Production](reports/figures/gas_production_trend.png)

**3. Daily Water Production Trends**

![Water Production](reports/figures/water_production_trend.png)

**4. Cumulative Oil Production**

![Cumulative Oil](reports/figures/cumulative_oil_production.png)

**5. Daily Water Cut Trends**

![Water Cut](reports/figures/water_cut_trend.png)

**6. Average Oil Production Rate by Well**

![Average Oil Rate](reports/figures/average_oil_rate_comparison.png)

Charts are saved under:

`reports/figures/`

The visualization module creates this directory automatically.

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

Execute the modules in this order from the project root directory.

**Step 1: Generate the raw dataset**

```bash
python src/dataset_generator.py
```

**Step 2: Clean and validate the dataset**

```bash
python src/data_cleaning.py
```

**Step 3: Analyze production performance**

```bash
python src/production_analysis.py
```

**Step 4: Generate visualization charts**

```bash
python src/visualization.py
```

Generated datasets are saved under `data/`, while the six charts are saved under `reports/figures/`.

## 12. Automated Testing

The project uses Python's built-in `unittest` framework.

### Run All Tests

```bash
python -m unittest discover -s tests -v
```

### Verified Test Results

| Test Module | Tests Passed |
|---|---:|
| Dataset Generator | 24 |
| Data Cleaning | 21 |
| Production Analysis | 26 |
| Visualization | 18 |
| **Total** | **89** |

**Combined test verification:** 89 passed, 0 failed, 0 errors.

Execution time may vary depending on the computer and environment.

The tests cover:

- Data generation and reproducibility.
- Input validation.
- Data cleaning and quality reporting.
- Production calculations.
- Cumulative oil calculations.
- Visualization input preparation.
- Chart generation and file creation.

## 13. Limitations

- The dataset is simulated and does not represent actual field production measurements.
- The project is intended for educational and analytical demonstration.
- The 100 psi pressure floor is a synthetic data-generation constraint.
- Cumulative oil calculations assume one full production day per record.
- Missing production days and variable production intervals are not time-weighted.
- The project does not include real-time production monitoring.
- The calculations and outputs are not certified for operational engineering decisions.

## 14. Future Improvements

Potential future development includes:

- Integration of real petroleum production datasets.
- Interactive production dashboards.
- Production forecasting using machine learning.
- Anomaly detection in production data.
- Decline curve analysis.
- Database integration.
- Automated engineering reporting.
- AI-assisted production data interpretation.

## 15. Project Documentation

This README provides the main project overview.

For detailed explanations of the project architecture, modules, calculations, installation, execution, testing, limitations, and independent use, see:

`KADAB_PROJECT_02_COMPLETE_MANUAL.md`

## 16. Author

**Ibrahim Adnan Aminu**

Petroleum Engineering

Bayero University Kano, Nigeria

**Technical Focus:** Petroleum Engineering, Python Programming, Data Analytics, and AI Engineering.

## 17. Conclusion

This project demonstrates how Python can support petroleum engineering data workflows through synthetic dataset generation, data cleaning, production performance analysis, visualization, and automated software testing.

It provides a foundation for more advanced petroleum data analytics and AI-driven engineering applications.

---

### Disclaimer

This project is an educational software prototype. Its synthetic data and calculations should not be used as a substitute for validated field data, engineering review, or operational decision-making.
