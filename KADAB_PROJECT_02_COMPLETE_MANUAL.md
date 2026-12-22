
# KADAB ENERGY GROUP
# PROJECT 02: PETROLEUM DATA VISUALIZATION
## COMPLETE PROJECT MANUAL

**Project:** Petroleum Data Visualization  
**Organization:** KADAB Energy Group  
**Division:** KADAB Intelligence  
**Version:** 1.0.0  
**Status:** Functionally Verified  
**Author:** Ibrahim Adnan Aminu  
**Technology:** Python, Pandas, NumPy, Matplotlib, Pytest  
**Environment:** Google Colab / Python  

---

# TABLE OF CONTENTS

1. Introduction
2. Project Purpose and Objectives
3. Project Scope
4. System Architecture
5. Project Directory Structure
6. Technologies and Dependencies
7. Understanding the Dataset
8. Understanding the Four Python Modules
9. Environment Installation
10. Running the Project in Google Colab
11. Dataset Generation
12. Data Cleaning
13. Production Analysis
14. Petroleum Engineering Calculations and Formulas
15. Data Visualization
16. Automated Testing
17. Independent Verification
18. Troubleshooting
19. GitHub Repository Management
20. Project Demonstration and Future Development
21. Limitations and Final Release Checklist

---

# CHAPTER 1: INTRODUCTION

Petroleum Data Visualization is a Python-based project developed to demonstrate how petroleum production data can be generated, cleaned, analyzed, and visualized.

The project uses a synthetic dataset representing five wells:

- TAURA-01
- TAURA-02
- KANO-01
- KANO-02
- BUK-01

Each well contains 30 days of production records.

The project demonstrates the use of Python programming and data analysis techniques in petroleum engineering.

It is an educational and portfolio project. The synthetic dataset does not represent actual field measurements.

# CHAPTER 2: PROJECT PURPOSE AND OBJECTIVES

The main purpose is to develop a reproducible petroleum production data analysis workflow.

Objectives:

1. Generate synthetic petroleum production data.
2. Organize production records in a structured dataset.
3. Detect and handle invalid data.
4. Calculate production performance indicators.
5. Calculate cumulative oil production.
6. Generate meaningful production charts.
7. Validate the project using automated tests.
8. Produce outputs that can be independently inspected.

# CHAPTER 3: PROJECT SCOPE

The project covers:

- Synthetic production data generation.
- Data cleaning and validation.
- Well performance analysis.
- Cumulative oil production calculations.
- Production trend visualization.
- Automated testing.
- Output integrity verification.

The project does not connect to live field instruments, production databases, or operating oil wells.

# CHAPTER 4: SYSTEM ARCHITECTURE

The project follows a four-stage workflow:

1. Dataset generation.
2. Data cleaning.
3. Production analysis.
4. Data visualization.

Workflow:

    Synthetic Dataset
           |
           v
    Dataset Generator
           |
           v
       Raw CSV
           |
           v
      Data Cleaning
           |
           v
     Cleaned CSV
           |
           v
   Production Analysis
           |
           v
   Analysis Results
           |
           v
    Visualization
           |
           v
       Six Charts

# CHAPTER 5: PROJECT DIRECTORY STRUCTURE

    petroleum-data-visualization/
    |
    |-- src/
    |   |-- dataset_generator.py
    |   |-- data_cleaning.py
    |   |-- production_analysis.py
    |   |-- visualization.py
    |
    |-- tests/
    |   |-- test_dataset_generator.py
    |   |-- test_data_cleaning.py
    |   |-- test_production_analysis.py
    |   |-- test_visualization.py
    |
    |-- data/
    |   |-- raw/
    |   |-- processed/
    |
    |-- reports/
    |   |-- figures/
    |
    |-- requirements.txt
    |-- README.md

# CHAPTER 6: TECHNOLOGIES AND DEPENDENCIES

The project uses:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Pytest | Automated testing |
| Google Colab | Development environment |
| GitHub | Version control and publication |

Dependencies:

    pandas>=2.0
    numpy>=1.24
    matplotlib>=3.7

Install dependencies:

    !pip install -r requirements.txt

# CHAPTER 7: UNDERSTANDING THE DATASET

The synthetic dataset contains 150 records.

There are five wells, with 30 daily records per well.

Seven columns are included:

| Column | Description | Unit |
|---|---|---|
| date | Production record date | Date |
| well_name | Well identification | Text |
| oil_rate | Daily oil production rate | STB/day |
| gas_rate | Daily gas production rate | MSCF/day |
| water_rate | Daily water production rate | STB/day |
| flowing_pressure | Flowing pressure | psi |
| water_cut | Water cut | % |

The dataset is generated for software development and educational analysis.

The pressure floor of 100 psi is an artificial constraint in the synthetic generator. It is not a real petroleum engineering operating limit.

# CHAPTER 8: UNDERSTANDING THE FOUR PYTHON MODULES

## 8.1 dataset_generator.py

Responsible for generating synthetic production records.

It creates five wells with 30 daily records per well.

Output:

    data/raw/petroleum_production.csv

## 8.2 data_cleaning.py

Responsible for validating and cleaning production data.

Its operations include:

- Date validation.
- Missing-value handling.
- Duplicate detection.
- Numeric-value validation.
- Well-name validation.
- Invalid and infinite-value handling.

Output:

    data/processed/cleaned_production.csv

## 8.3 production_analysis.py

Responsible for calculating production performance.

It produces:

- Well performance summaries.
- Average production indicators.
- Cumulative oil production.
- Well-level comparisons.

Outputs:

    data/processed/well_performance_summary.csv

    data/processed/cumulative_oil_production.csv

## 8.4 visualization.py

Responsible for creating production charts using Matplotlib.

It reads the processed data and generates six figures.

# CHAPTER 9: ENVIRONMENT INSTALLATION

Recommended environment:

- Google Colab.
- Python 3.
- Required project dependencies.

Install packages:

    !pip install pandas numpy matplotlib

For a local environment:

    pip install -r requirements.txt

# CHAPTER 10: RUNNING THE PROJECT IN GOOGLE COLAB

1. Open Google Colab.
2. Upload or clone the project repository.
3. Navigate to the project directory.
4. Install dependencies.
5. Run the Python modules in the correct order.
6. Inspect the generated CSV files.
7. Inspect the six charts.
8. Execute the test suite.

The project should be executed in this order:

    1. Dataset generation
    2. Data cleaning
    3. Production analysis
    4. Visualization
    5. Automated testing

# CHAPTER 11: DATASET GENERATION

The generator creates synthetic daily production records for five wells.

Expected dataset dimensions:

    Records: 150
    Wells: 5
    Records per well: 30
    Columns: 7

Expected raw output:

    data/raw/petroleum_production.csv

The generated dataset allows the remaining modules to operate using a consistent input structure.

# CHAPTER 12: DATA CLEANING

Data cleaning is necessary because raw production data may contain:

- Missing values.
- Duplicate records.
- Invalid dates.
- Invalid numeric values.
- Infinite values.
- Missing well names.

The cleaning module validates these conditions and prepares the dataset for analysis.

Latest verified execution:

    Input records: 150
    Retained records: 150
    Removed records: 0
    Missing values: 0
    Duplicate records: 0

These results describe the current synthetic dataset, not every possible input dataset.

# CHAPTER 13: PRODUCTION ANALYSIS

The analysis module calculates production performance for each well.

It generates:

1. Well performance summary.
2. Cumulative oil production.

The cumulative oil production output contains 150 records.

The well performance summary contains five well-level records.

Verified total oil production:

| Well | Total Oil (STB) |
|---|---:|
| BUK-01 | 14,256.89 |
| KANO-01 | 19,557.69 |
| KANO-02 | 16,896.66 |
| TAURA-01 | 24,727.74 |
| TAURA-02 | 22,118.16 |

These totals are calculated from the project's synthetic dataset.

# CHAPTER 14: PETROLEUM ENGINEERING CALCULATIONS AND FORMULAS

## 14.1 Average Oil Production Rate

For a well with n daily observations:

    Average Oil Rate = Sum of Daily Oil Rates / n

## 14.2 Cumulative Oil Production

For daily production rates:

    Cumulative Oil = Sum of Daily Oil Production

If each record represents one day:

    Cumulative Oil (STB) =
    Sum of Oil Rate (STB/day) x 1 day

## 14.3 Water Cut

    Water Cut (%) =
    Water Rate / (Oil Rate + Water Rate) x 100

## 14.4 Production Comparison

Production comparison evaluates the performance of different wells using their calculated production indicators.

## 14.5 Engineering Interpretation

Production rates and cumulative production are useful for understanding production performance.

However, actual engineering decisions require verified field data, appropriate operating context, and engineering review.

# CHAPTER 15: DATA VISUALIZATION

The visualization module generates six charts.

## Chart 1: Oil Production Trend

Shows daily oil production rates for the wells.

File:

    oil_production_trend.png

## Chart 2: Gas Production Trend

Shows daily gas production rates.

File:

    gas_production_trend.png

## Chart 3: Water Production Trend

Shows daily water production rates.

File:

    water_production_trend.png

## Chart 4: Cumulative Oil Production

Shows cumulative oil production over time.

File:

    cumulative_oil_production.png

## Chart 5: Water Cut Trend

Shows changes in water cut.

File:

    water_cut_trend.png

## Chart 6: Average Oil Rate Comparison

Compares average oil production rates across the wells.

File:

    average_oil_rate_comparison.png

All six charts are saved under:

    reports/figures/

# CHAPTER 16: AUTOMATED TESTING

Automated testing checks whether the project functions behave as expected.

The project contains four test modules:

    tests/test_dataset_generator.py

    tests/test_data_cleaning.py

    tests/test_production_analysis.py

    tests/test_visualization.py

Run the combined test suite:

    !python -m unittest discover -s tests -v

The latest combined verification recorded:

    Tests run: 89
    Passed: 89
    Failed: 0
    Errors: 0
    Execution time: 8.406 seconds

All four test modules passed together.

A passing test suite verifies the behaviours covered by the tests. It does not establish scientific validity or prove that the synthetic data represents actual field conditions.

# CHAPTER 17: INDEPENDENT VERIFICATION

The generated outputs were independently inspected.

Verified dataset dimensions:

| Output | Rows | Columns |
|---|---:|---:|
| Raw production | 150 | 7 |
| Cleaned production | 150 | 7 |
| Well performance summary | 5 | 11 |
| Cumulative oil production | 150 | 8 |

Additional verification:

- Five unique wells were present.
- No missing values were detected in the inspected outputs.
- No duplicate well/date records were detected.
- Cumulative oil totals matched the corresponding summary totals.
- All six generated PNG files were valid images.

Chart dimensions:

| Chart | Dimensions |
|---|---|
| Average oil comparison | 1980 x 1180 |
| Other five charts | 2180 x 1180 |

# CHAPTER 18: TROUBLESHOOTING

## ModuleNotFoundError

Cause: A required package or module cannot be imported.

Solution:

    !pip install -r requirements.txt

Check that the project root is the current working directory.

## FileNotFoundError

Cause: The expected input file does not exist at the specified location.

Solution:

- Check the project directory.
- Confirm that the previous pipeline stage completed.
- Confirm that the expected CSV file exists.

## Import Errors in Tests

Run tests from the project root:

    !python -m unittest discover -s tests -v

Check that the test files and source modules are present.

## Missing Charts

Confirm that the visualization module completed successfully and that the reports/figures directory exists.

# CHAPTER 19: GITHUB REPOSITORY MANAGEMENT

The project repository is:

    https://github.com/Ibrahim26169658/petroleum-data-visualization.git

GitHub provides:

- Public project visibility.
- Source-code history.
- Version tracking.
- Collaboration.
- Evidence of development progress.

Before publishing an updated version:

1. Inspect the existing remote repository.
2. Compare local and remote files.
3. Preserve existing commit history.
4. Review changes.
5. Test the final version.
6. Commit and push the approved updates.

Do not overwrite the existing repository without reviewing its history and contents.

# CHAPTER 20: PROJECT DEMONSTRATION AND FUTURE DEVELOPMENT

## 20.1 How to Demonstrate the Project

A professional demonstration should show:

1. Project directory structure.
2. Source code.
3. Synthetic dataset.
4. Cleaning process.
5. Production analysis.
6. Six charts.
7. Automated test results.
8. README and GitHub repository.

## 20.2 Portfolio Evidence

Useful evidence includes:

- Public GitHub repository.
- Source-code files.
- Generated CSV outputs.
- Chart images.
- Test execution output.
- Project documentation.
- A short demonstration recording.

## 20.3 Future Development

Possible improvements include:

- Real production dataset integration.
- Production decline analysis.
- Interactive dashboards.
- Reservoir and well performance indicators.
- Production forecasting.
- Automated reporting.
- Integration with future KADAB Intelligence products.

## 20.4 Relationship to DrillDoc AI

This project demonstrates foundational skills in petroleum data handling, Python development, data validation, and visualization.

These skills can contribute to future petroleum engineering software development.

However, this project is not itself DrillDoc AI and does not perform Daily Drilling Report intelligence or drilling-event analysis.

# CHAPTER 21: LIMITATIONS AND FINAL RELEASE CHECKLIST

## 21.1 Project Limitations

1. The dataset is synthetic.
2. No live field data is connected.
3. The results are not operational production forecasts.
4. The charts describe the generated dataset.
5. Automated tests cover implemented behaviours, not every possible real-world scenario.
6. Further validation is required before applying the workflow to actual field data.

## 21.2 Final Release Checklist

- [x] Dataset generation executed.
- [x] Data cleaning executed.
- [x] Production analysis executed.
- [x] Six charts generated.
- [x] Output integrity audit passed.
- [x] 89 automated tests passed.
- [x] README reviewed.
- [ ] Final GitHub synchronization completed.
- [ ] Final release ZIP independently inspected.
- [ ] Final release package approved.

## 21.3 Conclusion

Petroleum Data Visualization demonstrates a complete introductory workflow for petroleum production data generation, cleaning, analysis, and visualization.

The project establishes a foundation for further development in petroleum data analytics and engineering software.

The project is functionally verified based on the recorded execution and testing results. Final publication and release approval remain separate steps.

---

**KADAB ENERGY GROUP**  
**KADAB INTELLIGENCE**  
Petroleum Engineering | Data Analytics | Software Development
