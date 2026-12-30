# Day 2: Shop Inventory Manager

**Python Programming Internship**

## Project Overview

SmartMart General Store is a fictional shop inventory management system developed using Python.

It manages products, stock quantities, product searches, low-stock alerts, and total inventory value.

## Features

1. Add new products with unique SKUs.
2. Prevent duplicate product SKUs.
3. Increase or decrease product stock.
4. Prevent stock from going below zero.
5. Search products using case-insensitive partial matching.
6. Generate low-stock reports sorted by stock quantity.
7. Calculate total inventory value in PKR.
8. Display formatted inventory records.

## Data Structure

The project uses a **list of dictionaries**.

Each dictionary represents one product and contains:

- `sku`: Unique product identifier.
- `name`: Product name.
- `category`: Product category.
- `price`: Product price.
- `stock`: Available quantity.

A list of dictionaries keeps all product information together. It makes adding, updating, searching, and reporting easier.


## How to Run

Make sure Python 3 is installed.

Open the project folder in a terminal and run:

```bash
python inventory_manager.py
```

## Demo Tests

The main function demonstrates:

- Adding a new product.
- Updating stock after a sale.
- Restocking a product.
- Searching by partial product name.
- Generating a low-stock report.
- Calculating inventory value.
- Rejecting a duplicate SKU.
- Preventing overselling.

## Shop Information

**Shop Name:** SmartMart General Store

**Data:** Fictional products and invented inventory records.

