# Simple ETL Pipeline: CSV → Transform → Parquet + SQLite

## Overview
This project demonstrates a **beginner-friendly end-to-end Data Engineering pipeline**:

1. **Ingestion**: Reads raw orders data from a CSV file.  
2. **Transformation**: Cleans and standardizes data (dates, numeric types, etc.).  
3. **Load**: Saves cleaned data into:
   - **Parquet file** (`orders_clean.parquet`)
   - **SQLite database** (`orders.db`)  

This is a minimal, self-contained pipeline suitable for GitHub demonstration or interview portfolios.

---

## Folder Structure

