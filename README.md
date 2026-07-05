# Inventory Management System (Flask + CLI)

- This project is a simple Inventory Management System built using Flask and Python.
- It provides a REST API for managing inventory items and a CLI interface to interact with the API. 
- It also integrates the OpenFoodFacts API to fetch product details using barcodes.

## Features
- Add products to inventory (with barcode lookup)
- View all inventory items
- View a single product by ID
- Update product details (price and stock)
- Delete products
- An external API integration (OpenFoodFacts)

## Dependencies
- Flask
- requests

## How to Run
### Run the Flask server
```bash
python app.py
```
### Run the CLI in a second terminal
```bash
python cli.py
```
- Ensure the Flask server is running before starting the CLI terminal
- Interact with the API using the CLI menu