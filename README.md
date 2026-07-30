# MVP _ CSV Cleaning Pipeline

## Application Preview 
![Application Screenshot](screenshots/combined.png)

A simple Data Engineering project built using **Streamlit** and **PySpark**.

## Features

- Upload a CSV file
- Detect missing values
- Fill numeric null values using:
  - Mean
  - Median
- Preview original data
- Preview cleaned data
- Download cleaned CSV

## Tech Stack

- Python
- Streamlit
- PySpark
- Pandas

## Run Locally

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

## Future Improvements

- Remove duplicates
- Fix data types
- Convert text to lowercase
- Export as JSON
- Export as Parquet
- PostgreSQL Integration
- Metadata Logging
- Spark + HDFS