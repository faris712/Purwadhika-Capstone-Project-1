# 🛒 Store Product & Sales Management System (CLI App)
> **Purwadhika Data Science Module 1 Capstone Project**

A feature-rich Command Line Interface (CLI) application built with pure Python. The application provides a complete **CRUD (Create, Read, Update, Delete)** framework to manage store product inventory and daily sales transaction records efficiently.

---

## 📌 Project Overview

Small retail stores often require lightweight, reliable tools to manage inventory and keep track of daily sales without needing complex web architectures or database setups. 

This program solves that issue by offering a clean interactive CLI tool featuring input validation, defensive programming (graceful exit on `Ctrl+C` or `EOF`), data sorting, multi-attribute filtering, and missing data handling.

---

## ✨ Key Features

### 📦 Product Inventory Management
* **Create (Add Product):** Add new inventory items with auto-incrementing IDs, automatic string formatting (Title Case), and duplicate name prevention.
* **Read (Display Products):**
  * View all products in a clean tabular view.
  * Filter specific products by `ID`, `Name`, `Category`, `Stock`, or `Price`.
  * Sort products dynamically ascending or descending by any attribute.
* **Update (Modify Product):** Modify specific product fields (`ID`, `Name`, `Category`, `Stock`, `Price`) with pre-save confirmation screens.
* **Delete (Remove Product):** Delete items by individual Product ID or bulk-delete by Category with safety prompts.

### 💰 Sales Record Management
* **Create (Add Sales):** Record daily sales transactions linked to specific product IDs with auto-calculated total item counts and profit.
* **Read (Display Sales):**
  * View transaction logs with formatted dates (`YYYY-MM-DD`).
  * Query sales records by specific date.
  * Sort sales data by `Total Quantity` or `Profit`.
* **Update & Delete:** Modify transaction records or remove specific sales log entries safely.

---

## 🛠️ Data Structures & Defensive Design

* **Data Structures:** 
  * Products are maintained using a **List of Dictionaries** containing product metadata (`id`, `name`, `category`, `stock`, `price`).
  * Sales logs utilize a **Nested Dictionary** structure keyed by standard date strings (`YYYY-MM-DD`).
* **Input Validation & Safety:**
  * Strict constraints on date entry (`YYYY-MM-DD`) and numerical inputs.
  * Safe handling of missing values (`"N/A"` or missing keys) during display and sorting.
  * Handles `KeyboardInterrupt` (`Ctrl+C`) and `EOFError` gracefully to prevent crashes.

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/faris712/Purwadhika-Capstone-Project-1.git]([https://github.com/your-username/your-repo-name](https://github.com/faris712/Purwadhika-Capstone-Project-1.git)
   cd Purwadhika-Capstone-Project-1
   ```
2. **Run the script:**
   No external dependecies or third-party libraries required! Build strictly using Python built-in standard library functions.
   ```bash
   python "Faris Ridho_Capstone_Project_Store_Sales.py"
   ```

---

## 💻 Tech Stack

* **Language:** Python 3.14.3
* **Core Concepts:** Data Structures (Lists, Dictionaries, Tuples), Control Flow, Custom Functions, Sorting Algorithms, Defensive Programming, Input Validation
