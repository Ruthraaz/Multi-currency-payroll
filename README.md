# Multi-Currency Payroll Processor

# Description
A Python data pipeline designed to standardize and process employee payroll data across multiple currencies (BRL, USD, GBP). This project demonstrates the use of Lookup Tables and Data Enrichment to categorize employee pay scales.

# Key Features
- Scalable Currency Conversion: Uses a dictionary lookup table for easy expansion to new currencies.
- Data Standardization: Ensures all employee records follow a consistent schema.
- Automatic Classification: Categorizes employees into "Senior Pay" or "Standard Pay" based on their Euro-equivalent salary.
- JSON Output: Generates a clean, structured report ready for database integration.

# Tech Stack
- Language: Python 3.x
- Libraries: `json` (Standard Library)

# How to Run
1. Clone this repository.
2. Run the script:
   ```bash

   python main.py
