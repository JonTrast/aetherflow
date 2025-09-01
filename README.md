# AetherFlow

AetherFlow is an advanced CLI-powered ETL (Extract, Transform, Load) and visualization toolkit.

## Features

- Load CSV, JSON, and Excel files
- Apply data transformations (fillna, dropna, scale)
- Query datasets with Pandas expressions
- Visualize data histograms

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py ingest data.csv
python main.py transform fillna column_name 0
python main.py query "column_name > 100"
python main.py visualize output.png
```
