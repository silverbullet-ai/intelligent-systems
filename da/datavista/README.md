# DATAVISTA — Data Analytics & Exploration Workbench

<p align="center">
  <strong>From Raw Data to Clear Insights.</strong>
</p>

<p align="center">
  <img src="assets/datavista_logo.png" alt="DATAVISTA Logo" width="450">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-1.0.0-2563EB?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Testing-pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest">
  <img src="https://img.shields.io/badge/Status-Live-16A34A?style=for-the-badge" alt="Status">
</p>

---

## Overview

**DATAVISTA** is a Python-based Data Analytics & Exploration Workbench built to make dataset exploration, statistical analysis, visualization, and reporting more accessible.

It provides an integrated environment where users can upload datasets, examine their structure, assess data quality, perform analytical operations, and uncover meaningful insights through interactive visualizations.

Developed using Streamlit, DATAVISTA follows a modular architecture that organizes data ingestion, analysis, exploratory data analysis, visualization, and reporting into dedicated components.

## Live Application

**[Launch DATAVISTA](https://datavista-app.streamlit.app/)**

Explore DATAVISTA directly through its live Streamlit Community Cloud deployment.

## Features

### Data Exploration

- Upload CSV datasets for analysis.
- Preview and inspect uploaded datasets.
- Examine dataset dimensions and structural information.
- Explore column data types and descriptive statistics.
- Identify missing values and other data quality issues.

### Data Analysis

- Generate descriptive statistical summaries.
- Examine numerical and categorical data.
- Explore dataset characteristics and analytical insights.
- Assess data quality through statistical measures.

### Interactive Visualizations

- Generate interactive charts and graphical representations.
- Explore numerical and categorical variables visually.
- Identify patterns and relationships within datasets.
- Interact with visualizations to better understand analytical results.

### Advanced Statistical Analysis

- Perform correlation analysis.
- Detect statistical outliers.
- Examine relationships between numerical variables.
- Apply additional statistical techniques to investigate datasets.

### Exploratory Data Analysis

- Perform automated Exploratory Data Analysis (EDA).
- Generate dataset profiles and statistical summaries.
- Examine numerical and categorical features.
- Identify missing values and potential data quality concerns.
- Discover patterns and characteristics within datasets.

### Reports and Downloads

- Generate analytical and data quality reports.
- Review analysis results and summaries.
- Download generated reports.
- Export analytical outputs for further use.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Core programming language |
| Streamlit | Web application framework |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| OpenPyXL | Excel file handling |
| Plotly | Interactive data visualization |
| SciPy | Scientific and statistical computing |
| pytest | Automated testing |
| Streamlit Community Cloud | Application deployment |

## Project Structure

```text
datavista/
│
├── assets/
│   ├── datavista_logo.png
│   └── datavista_favicon.png
│
├── modules/
│   ├── __init__.py
│   ├── advanced_analysis.py
│   ├── analysis.py
│   ├── app_info.py
│   ├── eda.py
│   ├── ingestion.py
│   ├── reporting.py
│   └── visualization.py
│
├── tests/
│   ├── test_advanced_analysis.py
│   ├── test_analysis.py
│   ├── test_app_info.py
│   ├── test_eda.py
│   ├── test_ingestion.py
│   ├── test_reporting.py
│   └── test_visualization.py
│
├── app.py
├── learnings.ipynb
├── pytest.ini
├── requirements.txt
├── LICENSE
└── README.md
```

### Core Components

| File / Directory | Description |
|---|---|
| `app.py` | Main Streamlit application and navigation |
| `assets/` | Application logo and favicon |
| `modules/` | Core application modules and functionality |
| `modules/ingestion.py` | Dataset ingestion and handling |
| `modules/analysis.py` | Data analysis and statistical summaries |
| `modules/visualization.py` | Interactive data visualization |
| `modules/advanced_analysis.py` | Advanced statistical analysis |
| `modules/eda.py` | Automated Exploratory Data Analysis |
| `modules/reporting.py` | Analytical report generation and exports |
| `modules/app_info.py` | Centralized application metadata and branding |
| `tests/` | Automated test suite |
| `learnings.ipynb` | Technical documentation and development learnings |
| `pytest.ini` | pytest configuration |
| `requirements.txt` | Project dependencies |
| `LICENSE` | MIT License |

## Installation and Local Setup

Follow the steps below to set up and run DATAVISTA on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/silverbullet-ai/intelligent-systems.git
```

### 2. Navigate to the Project Directory

```bash
cd intelligent-systems/da/datavista
```

### 3. Create a Virtual Environment

```bash
python -m venv datavista-env
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\datavista-env\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source datavista-env/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Launch the Application

```bash
streamlit run app.py
```

Once started, DATAVISTA will be accessible through your browser at:

```text
http://localhost:8501
```

## Testing

DATAVISTA uses **pytest** to automate testing and verify the functionality of its individual application modules.

The test suite follows the project's modular architecture, with dedicated test files for the corresponding components.

### Run the Complete Test Suite

Execute all available tests from the project root:

```bash
pytest -v
```

### Run Module-Specific Tests

To execute tests for an individual module:

```bash
pytest tests/test_ingestion.py -v
```

Replace `test_ingestion.py` with the corresponding test filename to test another module.

### Test Configuration

The project uses `pytest.ini` to centralize test discovery and execution settings.

```ini
[pytest]
testpaths = tests
python_files = test_*.py
pythonpath = .
```

## Learning and Documentation

DATAVISTA includes a dedicated Jupyter Notebook, `learnings.ipynb`, maintained throughout the development process.

It serves as a technical learning journal, documenting concepts, implementation approaches, practical examples, and lessons learned while building the application.

The notebook also includes documentation of automated testing with pytest, connecting the project's implementation with the testing concepts applied during development.

## Deployment

DATAVISTA is deployed using **Streamlit Community Cloud**, making the application accessible through a public web interface without requiring users to install it locally.

**[Visit the Live Application](https://datavista-app.streamlit.app/)**

### Deployment Configuration

| Setting | Value |
|---|---|
| Platform | Streamlit Community Cloud |
| Repository | `silverbullet-ai/intelligent-systems` |
| Branch | `main` |
| Application Directory | `da/datavista` |
| Entry Point | `app.py` |
| Python Version | 3.14 |

Streamlit Community Cloud is connected to the GitHub repository and supports automatic redeployment when updated changes are pushed to the configured branch.

## Future Improvements

Potential enhancements for future versions of DATAVISTA include:

- Expanded dataset processing and data cleaning capabilities.
- Additional statistical analysis techniques.
- More interactive visualization options.
- Enhanced reporting and export formats.
- Advanced dataset profiling and analytical insights.
- Further improvements to the overall analytical workflow.

## Author

**Aahish Aayan (Silver Bullet)**

AI & Machine Learning Graduate | Data Science & Applied AI

- GitHub: [@silverbullet-ai](https://github.com/silverbullet-ai)
- Project Repository: [Intelligent Systems](https://github.com/silverbullet-ai/intelligent-systems)

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for the complete license terms.

---

<p align="center">
  <strong>DATAVISTA — From Raw Data to Clear Insights.</strong>
</p>