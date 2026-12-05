Petroleum Data Visualization

A Python-based Petroleum Engineering project for generating, cleaning, analyzing, and visualizing simulated oil and gas production data across multiple wells.

1. Project Overview

Petroleum production data contains important information used to understand well performance, monitor production trends, and compare operating behaviour between wells.

This project develops a Python workflow that:

* Generates simulated daily petroleum production data.
* Cleans and validates production records.
* Calculates well production performance indicators.
* Computes cumulative oil production.
* Produces six engineering visualization charts.
* Uses automated unit tests to verify the main functions.

Project classification: Educational Petroleum Engineering and Python portfolio project.

Data classification: Synthetic/simulated data, not actual field measurements.

2. Project Objectives

The main objectives are to:

1. Develop a reproducible petroleum production dataset.
2. Apply data validation and cleaning techniques.
3. Calculate oil, gas, and water production indicators.
4. Compare the performance of multiple wells.
5. Visualize production trends using Python.
6. demonstrate software testing and structured project development.

3. Technologies Used

Technology	Purpose
Python	Main programming language
Pandas	Data manipulation and analysis
NumPy	Numerical operations and simulated data generation
Matplotlib	Production data visualization
unittest	Automated testing
Git and GitHub	Version control and project hosting
Google Colab	Development and execution environment

4. Project Architecture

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
│   └── figures/
│
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore

Generated data and chart files are created when the relevant scripts are executed.

5. Dataset Description

The dataset contains simulated daily production records for five wells over 30 days.

Wells included:

* TAURA-01
* TAURA-02
* KANO-01
* KANO-02
* BUK-01

Dataset size: 150 records and 7 columns.

Column	Description	Unit
date	Production record date	Date
well_name	Well identification	—
oil_rate	Daily oil production rate	STB/day
gas_rate	Daily gas production rate	MSCF/day
water_rate	Daily water production rate	STB/day
flowing_pressure	Flowing pressure	psi
water_cut	Water fraction of total liquid production	%

The dataset generator uses a fixed random seed by default to support reproducible results.

6. Engineering Calculations

6.1 Water Cut

Water cut represents the proportion of water in total liquid production.

Water cut (%) = [Water Rate / (Oil Rate + Water Rate)] × 100

6.2 Total Liquid Production

Total Liquid Rate = Oil Rate + Water Rate

6.3 Gas-Oil Ratio (GOR)

GOR is calculated using total gas production divided by total oil production.

GOR = Total Gas Production / Total Oil Production

Unit: MSCF/STB.

6.4 Average Production Rate

Average Production Rate = Sum of Recorded Production Rates / Number of Records

6.5 Cumulative Oil Production

Cumulative oil production is calculated by adding daily oil production across successive records for each well.

Cumulative Oil = Σ (Daily Oil Rate × Production Time)

The implementation assumes each record represents one full production day. Therefore, cumulative oil is calculated using the running sum of daily oil rates.

7. Data Cleaning and Validation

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

A data quality report records the original number of records, cleaned records, removed records, missing values, and remaining duplicates.

8. Production Analysis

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

9. Production Visualizations

The visualization module generates six charts.

1. Daily Oil Production Trends — compares daily oil production rates across the five wells.
2. Daily Gas Production Trends — compares daily gas production rates.
3. Daily Water Production Trends — displays daily water production behaviour.
4. Cumulative Oil Production — compares cumulative oil production between wells.
5. Daily Water Cut Trends — displays changes in water cut over time.
6. Average Oil Production Rate by Well — compares average oil production rates.

All charts include appropriate titles, engineering units, axis labels, and legends where applicable.

Generated charts are saved in:

reports/figures/

10. Installation

Clone the repository:

git clone https://github.com/Ibrahim26169658/petroleum-data-visualization.git

Enter the project directory:

cd petroleum-data-visualization

Install the required dependencies:

pip install -r requirements.txt

11. Running the Project

Execute the modules in the following order.

Step 1: Generate the raw dataset

python -m src.dataset_generator

Step 2: Clean and validate the dataset

python -m src.data_cleaning

Step 3: Analyze production performance

python -m src.production_analysis

Step 4: Generate visualization charts

python -m src.visualization

The generated datasets are saved under data/, while the six visualization charts are saved under reports/figures/.

12. Automated Testing

The project uses Python’s built-in unittest framework.

Run all tests:

python -m unittest discover -s tests -v

Test Results

Test Module	Tests Passed
Dataset Generator	11
Data Cleaning	13
Production Analysis	18
Visualization	11
Total	53

Verification result: 53 passed, 0 failed, 0 errors.

The tests cover data generation, validation, cleaning, production calculations, cumulative production, chart generation, and input handling.

13. Limitations

* The dataset is simulated and does not represent actual field production measurements.
* The project is intended for educational and analytical demonstration.
* Cumulative oil calculations assume one full production day per record.
* The project does not include real-time production monitoring.
* The calculations and outputs are not certified for operational engineering decisions.

14. Future Improvements

Potential future development includes:

* Integration of real petroleum production datasets.
* Interactive dashboards.
* Production forecasting using machine learning.
* Anomaly detection in production data.
* Decline curve analysis.
* Database integration.
* Automated engineering reporting.
* AI-assisted production data interpretation.

15. Author

Ibrahim Adnan Aminu

Petroleum Engineering
Bayero University Kano, Nigeria

Technical Focus: Petroleum Engineering, Python Programming, Data Analytics, and AI Engineering.

16. Conclusion

This project demonstrates how Python can support petroleum engineering data workflows through synthetic dataset generation, data cleaning, production performance analysis, visualization, and automated software testing.

It provides a foundation for more advanced petroleum data analytics and AI-driven engineering applications.

⸻

Disclaimer: This project is an educational software prototype. Its synthetic data and calculations should not be used as a substitute for validated field data, engineering review, or operational decision-making.
