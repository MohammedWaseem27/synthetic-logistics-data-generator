# Synthetic Logistics Data Generator

## Project Overview

This project generates realistic synthetic shipment data for Supply Chain and Logistics Analytics using Python. The dataset simulates shipment operations, delivery performance, transportation costs, shipping revenue and customer satisfaction.

## Objectives

- Generate realistic synthetic logistics data.
- Simulate shipment and delivery operations.
- Maintain logical relationships between dataset attributes.
- Support data analytics and business intelligence projects.
- Export structured data in CSV format.

## Technologies Used

- Python
- Pandas
- Random
- Math
- Datetime
- Jupyter Notebook
- Visual Studio Code

## Dataset Information

- Total Records: 5,000
- Total Features: 21
- File Format: CSV
- Domain: Supply Chain and Logistics Analytics
- Currency: INR
- Data Period: January 1 – December 15, 2026

## Project Structure

- utilities.py — Individual data generation functions.
- shipment_generator.py — Combines attributes into shipment records.
- generate.ipynb — Data generation, validation and CSV export.
- logistics_data.csv — Final synthetic dataset.
- requirements.txt — Required Python dependencies.
- README.md — Project documentation.

## Key Features

- Unique shipment IDs
- Multiple product categories
- Indian city-based shipment routes
- Approximate distance calculation
- Multiple shipping and transportation methods
- Delivery delay simulation
- Shipping charge and transportation cost calculation
- Shipment profitability calculation
- Customer satisfaction ratings
- Data consistency validation
- Reproducible synthetic data generation

## Potential Analytics Use Cases

- On-time delivery analysis
- Courier partner performance analysis
- Transportation cost analysis
- Shipment profitability analysis
- Customer satisfaction analysis
- Monthly shipment trends
- Route performance analysis
- Power BI dashboard development

## Installation

Install the required dependencies using:

`pip install -r requirements.txt`

Open generate.ipynb in Jupyter Notebook or VS Code and execute all cells sequentially.

## Dataset Assumptions

Distances are approximate road-equivalent distances. Courier labels and business performance are simulated. Shipping charges represent quoted charges, while shipment profit is calculated only for delivered shipments. Missing delivery dates and customer ratings are intentional.

## Disclaimer

This dataset is entirely synthetic and has been generated for educational, research and data analytics purposes. It does not represent actual customers, shipments or business performance.

## Author

**Mohammed Waseemuddin**  
B.E. in Artificial Intelligence and Data Science.
