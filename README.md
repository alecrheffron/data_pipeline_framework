# Data Pipeline Framework

This repository provides a reusable framework for building end-to-end data pipelines, including data extraction, transformation, storage, and optional machine learning workflows.

This framework is used to build repeatable data pipeline projects with consistent structure and workflow.

## Purpose

The goal of this project is to standardize the process of building data pipelines so that new projects can be developed quickly and consistently. This structure supports multiple data sources (CSV, API, web scraping) and scalable data processing workflows.

## Tech Stack

- Python
- Pandas
- SQLAlchemy
- SQLite
- Scikit-learn (optional)
- Pytest

## Pipeline Flow

1. Extract data from source (CSV, API, or web scraping)
2. Transform and clean data
3. Load data into SQLite database
4. (Optional) Train machine learning model

## Project Structure

- `src/etl/` — extract, transform, and load logic
- `src/warehouse/` — database connection and storage logic
- `src/ml/` — optional machine learning workflows
- `src/utils/` — configuration and helper functions
- `tests/` — unit tests
- `data/` — raw and processed data storage

## How to Use

1. Replace extraction logic in `src/etl/extract.py`
2. Modify transformation logic in `src/etl/transform.py`
3. Adjust database logic in `src/warehouse/db.py`
4. (Optional) Add model training in `src/ml/train.py`

## How to Run

```bash
python main.py