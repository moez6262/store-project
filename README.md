# Store Management System

A Python-based inventory management system built using Object-Oriented Programming (OOP).

This project allows users to manage products, track sales, and store data using JSON files.

## Features

- Add new products
- Display all products
- Search for products by name
- Sell products
- Update product prices
- Update product stock
- Delete products
- Restock existing products
- Track sales history
- Calculate total sales and average sales
- Save and load data using JSON
- Handle invalid inputs and errors
- Rollback changes if saving fails
- Atomic data saving to prevent data corruption

## Technologies

- Python
- Object-Oriented Programming (OOP)
- JSON
- Git
- GitHub

## Project Structure

```text
store-project/
│
├── store.py
├── store_data.json
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/moez6262/store-project.git
```

### 2. Navigate to the project folder

```bash
cd store-project
```

### 3. Run the application

```bash
python store.py
```

## Data Storage

The application uses a JSON file (`store_data.json`) to save product information and sales history.

Data is automatically loaded when the application starts and saved when changes are made.

## Error Handling and Data Safety

- Validates product prices and quantities.
- Handles invalid user inputs.
- Uses atomic saving with a temporary file.
- Restores previous in-memory data if saving fails.

## Author

**moez6262**

GitHub: [moez6262](https://github.com/moez6262)       