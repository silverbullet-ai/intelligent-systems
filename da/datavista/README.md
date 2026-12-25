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

**DATAVISTA** is a Python-based Data Analytics & Exploration Workbench designed to simplify dataset exploration, statistical analysis, visualization, and reporting.

The application provides an integrated workspace where users can upload datasets, inspect their structure, explore data quality, perform analytical operations, and discover meaningful patterns through interactive visualizations.

Built using Streamlit, DATAVISTA follows a modular architecture that separates data ingestion, analysis, visualization, reporting, and application functionality.

## Live Application

**[Launch DATAVISTA](https://datavista-app.streamlit.app/)**

Explore the application directly through Streamlit Community Cloud.

## Features

### Data Exploration

- CSV dataset upload.
- Dataset preview and inspection.
- Dataset dimensions and structural information.
- Column-level data types and statistics.
- Missing-value and data quality analysis.

### Data Analysis

- Statistical summaries.
- Descriptive statistical analysis.
- Dataset-level analytical insights.
- Data quality assessment.

### Interactive Visualizations

- Interactive charts and graphical representations.
- Visual exploration of numerical and categorical data.
- Multiple visualization options.
- Interactive data interpretation.

### Advanced Statistical Analysis

- Correlation analysis.
- Outlier detection.
- Statistical investigation of datasets.
- Additional analytical techniques.

### Exploratory Data Analysis

- Automated exploratory analysis.
- Dataset profiling.
- Statistical summaries.
- Identification of data quality issues.
- Insights into numerical and categorical features.

### Reports and Downloads

- Generate analytical reports.
- Review analysis results.
- Download generated reports.
- Export analytical outputs.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application framework |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Plotly | Interactive data visualization |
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
├── LICENSE
├── README.md
└── requirements.txt
```

### Core Files

| File / Directory | Description |
|---|---|
| `app.py` | Main Streamlit application and navigation |
| `modules/` | Modular implementation of application functionality |
| `modules/ingestion.py` | Dataset ingestion and handling |
| `modules/analysis.py` | Data analysis functionality |
| `modules/visualization.py` | Interactive visualization functionality |
| `modules/advanced_analysis.py` | Advanced statistical analysis |
| `modules/eda.py` | Exploratory Data Analysis |
| `modules/reporting.py` | Report generation and output handling |
| `modules/app_info.py` | Centralized application metadata and branding |
| `tests/` | Automated test modules |
| `learnings.ipynb` | Technical notes and implementation learnings |
| `pytest.ini` | pytest configuration |
| `requirements.txt` | Project dependencies |

## Installation and Local Setup

Follow these steps to run DATAVISTA locally.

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

### 6. Run the Application

```bash
streamlit run app.py
```

The application will be available locally at:

```text
http://localhost:8501
```

## Testing

DATAVISTA uses **pytest** for automated testing and verification of its application modules.

The test suite is organized into individual test files corresponding to the application's modular architecture.

### Run the Complete Test Suite

```bash
pytest -v
```

### Run Tests for a Specific Module

```bash
pytest tests/test_ingestion.py -v
```

Replace the filename with the relevant test module to execute other module-specific tests.

### Test Configuration

The project uses `pytest.ini` to configure test discovery and execution.

```ini
[pytest]
testpaths = tests
python_files = test_*.py
pythonpath = .
```

## Learning and Documentation

The project includes `learnings.ipynb`, a Jupyter Notebook maintained alongside development.

It documents technical concepts, implementation decisions, examples, and lessons learned throughout the development process, including automated testing with pytest.

## Deployment

DATAVISTA is deployed using **Streamlit Community Cloud**.

**[Visit the Live Application](https://datavista-app.streamlit.app/)**

### Deployment Configuration

| Setting | Value |
|---|---|
| Platform | Streamlit Community Cloud |
| Repository | `silverbullet-ai/intelligent-systems` |
| Branch | `main` |
| Application Directory | `da/datavista` |
| Entry Point | `app.py` |

Streamlit Community Cloud supports automatic application redeployment when changes are pushed to the connected GitHub repository.

## Future Improvements

- Additional data processing and cleaning capabilities.
- Expanded statistical analysis techniques.
- More interactive visualization options.
- Enhanced reporting and export formats.
- Additional dataset profiling capabilities.
- Further improvements to analytical workflows.

## Author

**Aahish Aayan (Silver Bullet)**

AI & Machine Learning Graduate | Data Science & Applied AI

- GitHub: [@silverbullet-ai](https://github.com/silverbullet-ai)
- Project Repository: [Intelligent Systems](https://github.com/silverbullet-ai/intelligent-systems)

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <strong>DATAVISTA — From Raw Data to Clear Insights.</strong>
</p>