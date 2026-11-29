<div align="center">

# 💊 MediQuick
### Modular Console Pharmacy Billing, Prescription Compliance & Inventory System

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/Dependencies-Standard_Library_Only-16A34A?style=for-the-badge)](#quickstart)
[![Architecture](https://img.shields.io/badge/Architecture-Modular_OOP-0F4761?style=for-the-badge)](#architecture)
[![Unit Tests](https://img.shields.io/badge/Unit_Tests-10%2F10_Passing-15803D?style=for-the-badge)](#testing)

*A fast, crash-proof Python CLI application for pharmacy counter operations — combining role-based inventory control, mandatory prescription checks, real-time CSV persistence, and automated 12% GST billing.*

</div>

---

## ✨ Key Features

| Module | Capabilities |
| :--- | :--- |
| **🔐 Staff Administration** | Single-attempt password gate (`admin123`), live stock inspection (`Out of stock` indicator at `0`), unique medicine registration, and instant price/stock updates. |
| **🩺 Prescription Compliance** | Automatically flags prescription-only formulations (`rx = Y`) and enforces explicit `y/n` buyer confirmation before adding restricted medicines to the cart. |
| **🛒 Customer Shopping Cart** | Case-insensitive partial name search, duplicate-item quantity merging, item removal, and stock overflow protection via `InsufficientStockError`. |
| **🧾 Automated 12% GST Billing** | Assigns running session order numbers (`1001+`), computes itemized line totals, applies flat **12% GST**, rounds to 2 decimals, and deducts stock on checkout. |
| **💾 Zero-Loss CSV Persistence** | Loads inventory from `medicines.csv` on startup (with graceful missing-file recovery) and writes every stock or catalogue update immediately to disk. |
| **🛡️ Crash-Proof Input Layer** | Dedicated validation helpers (`prompt_str`, `prompt_int`, `prompt_float`, `prompt_yes_no`) eliminate `ValueError` crashes on invalid counter keystrokes. |

---

## 🏗️ Architecture

MediQuick separates domain entities, custom exceptions, CSV storage, and console presentation into clean single-responsibility modules:

```mermaid
flowchart TD
    Main["app/main.py<br/>Entry Point & Main Loop"] --> UI["app/ui.py<br/>Console Menus & Input Helpers"]
    UI --> Pharm["app/pharmacy.py<br/>Pharmacy Catalogue & Search"]
    UI --> Cart["app/models/cart.py<br/>Cart & 12% GST Billing Engine"]
    Pharm <--> CSV[("medicines.csv<br/>Persistent Storage")]
    Pharm --> Med["app/models/medicine.py<br/>Medicine Entity & Stock Deduction"]
    Cart --> Med
    Cart -.->|raises| Err["app/exceptions/insufficient_stock_error.py<br/>InsufficientStockError"]
```

### Project Structure

```text
mediquick-pharmacy-billing/
├── app/
│   ├── exceptions/
│   │   └── insufficient_stock_error.py   # Custom exception when requested qty > stock
│   ├── models/
│   │   ├── medicine.py                   # Medicine model (code, name, category, price, stock, rx)
│   │   └── cart.py                       # Cart aggregation, 12% GST & calculate_totals()
│   ├── tests/
│   │   └── test_calculations.py          # 10 automated unittest cases (totals, GST, rounding, stock)
│   ├── pharmacy.py                       # In-memory catalogue, search & CSV persistence
│   ├── ui.py                             # Defensive input prompts, Staff/Customer flows & bill printer
│   └── main.py                           # Application lifecycle & graceful exit handler
├── medicines.csv                         # Persistent CSV medicine inventory
├── requirements.txt                      # Standard library manifest (zero external packages)
└── start.sh                              # Convenience launch script
```

---

## 🖥️ Sample Checkout & 12% GST Receipt

When a customer completes an order, MediQuick deducts sold units from `medicines.csv` and prints a formatted counter receipt:

```text
------ MediQuick Bill ------
Order No: 1001
Paracetamol 500mg      2 x 25.00         50.00
Cough Syrup 100ml      1 x 70.00         70.00
----------------------------------------------
Subtotal                                120.00
GST (12%)                                14.40
----------------------------------------------
Grand Total                             134.40
----------------------------------------------
Thank you! Collect at the counter.
```

---

## 🚀 Quickstart

1. **Clone the repository**
   ```bash
   git clone [https://github.com/Shadan-2026/](https://github.com/Shadan-2026/)<your-mediquick-repo-name>.git
   cd <your-mediquick-repo-name>
   ```

2. **Run the application** *(Python 3.10+ required — no external `pip` packages needed)*
   ```bash
   python -m app.main
   ```

---

## 🧪 Testing

Run the automated `unittest` suite covering line totals, multi-item subtotals, flat 12% GST, rounding precision, item removal, and stock overflow guards:

```bash
python -m unittest discover -s app/tests -t . -v
```

```text
----------------------------------------------------------------------
Ran 10 tests in 0.003s

OK
```
