# Python Inventory Management System

This project is a simple **Inventory Management System** built as part of the Python Fundamentals coursework.

The program allows users to:

- Add new inventory items  
- View all items  
- Update quantities  
- Remove items  
- Save and load inventory from a file  

It also demonstrates important Python concepts such as:

- Dictionaries, lists, sets  
- Conditional statements & loops  
- Functions  
- Object-Oriented Programming (classes & inheritance)  
- File handling  
- Basic exception handling
  

---

## Features Implemented

- [x] Menu-driven system  
- [x] Add / View / Update / Remove items  
- [x] Inventory stored in a dictionary  
- [x] Product class with attributes  
- [x] PerishableProduct subclass with expiration date  
- [x] File saving (`inventory.txt`)  
- [x] File loading at startup  
- [x] Error handling for invalid input  

---

## Class Structure

- **Product**  
  - id, name, brand, price, quantity, category  
  - `update_quantity()`  
  - `display()`  

- **PerishableProduct (inherits Product)**  
  - expiration date  
  - overrides `display()`  

---

##  How to Run

Make sure you have Python installed.

Open a terminal in the project folder and run:

