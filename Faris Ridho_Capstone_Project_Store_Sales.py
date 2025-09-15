# LIST OF PRODUCTS (list of dictionaries)
products = [
    {"id": 1, "name": "Laptop", "category": "Electronics", "stock": 5, "price": 10000000},
    {"id": 2, "name": "Phone", "category": "Electronics", "stock": 15, "price": 3000000},
    {"id": 3, "name": "Tablet", "category":"Electronics", "stock": 10, "price": 5000000},
    {"id": 4, "name": "Headphone", "category": "Electronics", "stock": 10, "price": 250000 },
    {"id": 5, "name": "T-Shirt", "category": "Clothing", "stock": 30, "price": 75000},
    {"id": 6, "name": "Jeans", "category": "Clothing", "stock": 20, "price": 200000},
    {"id": 7, "name": "Shoes", "category": "Clothing", "stock": 15, "price": 350000},
    {"id": 8, "name": "Rice (5 Kg)", "category": "Food", "stock": 25, "price": 65000},
    {"id": 9, "name": "Cooking Oil", "category": "Food", "stock": 20, "price": 40000},
    {"id": 10, "name": "Instant Noodles (1 Pack)", "category": "Food", "stock": 100, "price": 3500},
    {"id": 11, "name": "Sugar (1 Kg)", "stock": 20, "price": 25000},
    {"id": 12, "name": "Toy Car", "category": "Toy", "stock": 10},
    {"id": 13, "name": "Cartoon Figurine", "stock": 20, "price": 100000},
    {"id": 14, "name": "Cap", "category": "Clothing", "stock": 30},
    {"id": 15, "name": "Animal Plushie", "category": "Toy", "stock": "N/A"}
    ]

# DICT OF SALES
# Products in value of date is a list of dictionaries
sales = {
    "2025-09-02": {"products": [{"name": "Headphone", "quantity": 1}, {"name": "Phone", "quantity": 2}], "total quantity": 3, "profit": 6250000},
    "2025-09-01": {"products": [{"name": "T-Shirt", "quantity": 2}, {"name": "Jeans", "quantity": 2}], "total quantity": 4, "profit": 550000},
    "2025-09-05": {"products": [{"name": "Laptop", "quantity": 1}, {"name": "Instant Noodles (1 Pack)", "quantity": 10}], "total quantity": 11, "profit": 10035000},
    "2025-09-03": {"products": [{"name": "Rice (5 Kg)", "quantity": 2}, {"name": "Cooking Oil", "quantity": 1}, {"name": "Shoes", "quantity": 1}], "total quantity": 4, "profit": 520000},
    "2025-09-04": {"total quantity": 0},
    "2025-09-06": {"products": [{"name": "Laptop", "quantity": "N/A"}, {"name": "Laptop"}], "profit": 100000}
}

# PRIORITY KEYS
products_priority_key = ["id", "name", "category", "stock", "price"]                # Products
sales_priority_key = ["products", "total quantity", "profit"]                       # Sales

# MISC FUNCTION FOR INPUT (with EOF handling)
def get_input(prompt):
    try:
        return input(prompt).strip()
    except EOFError:
        print("\nNo input detected (EOF). Exiting program safely...")
        exit()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user (Ctrl+C). Exiting...")
        exit()


# FUNCTION TO ADD DATE
def add_date():
    while True:
        year = input("Enter year: ").strip()   # User input year
        if year.isdigit():   # Makes sure input year is a 1-4 digit
            year = int(year)    # turns it into integer
            if year >= 1:   # Makes sure input year is more than 1
                break
        print("Invalid input. Please enter a number.")
    while True:
        month = input("Enter month: ").strip()  # User input month
        if month.isdigit() and len(month) <= 2:     # Makes sure input month is a 1-2 digit
            month = int(month)  # turns it into integer
            if 1 <= month <= 12:    # Makes sure month is restricted to 1-12
                break
        print("Invalid input. Please enter a number between 1-12.")
    while True:
        day = input("Enter day(1-31): ").strip()  # User input day
        if day.isdigit() and len(day)<= 2:   # Makes sure input day is a 1-2 digit
            day = int(day)
            if 1 <= day <= 31:      # Makes sure day is restricted to 1-31 number
                break
        print("Invalid input. Please enter a number between 1-31. ")
    return f"{year:04}-{month:02}-{day:02}"    # Return result as string  YYYY-MM-DD

# FUNCTION TO FIND A SPECIFIC KEY IN A LIST OF DICTS OR DICT OF DICTS
def find_dict(dict_key: str, user_input, data) -> list:

    # Using list comprehension and get() function
    # By default it's an empty list
    results = []

    # For list of dictionaries
    if isinstance(data, list):
        results = [d for d in data if isinstance(d, dict) and d.get(dict_key) == user_input]
    
    # For dictionary of dictionaries
    elif isinstance(data, dict):
        results = [d for d in data.values() if isinstance(d, dict) and d.get(dict_key) == user_input]
    
    else:
        raise TypeError("Data must be a list of dictionaries or dictionary of dictionaries.")
    
    # Return as a list of dictionaries
    return results

# FUNCTION TO FIND A SPECIFIC PRODUCT IN A SALE
def find_product_sales(user_input: str, data: dict) -> list:

    # By default it's an empty list
    results = []
    
    # Data has to be a dictionary => dictionary of dictionaries
    if isinstance(data, dict):

        # Key: Date and Value: Sale
        # Key: "products" and Value: list of dictionaries
        # "2025-09-06": {"products": [{"name": "Laptop", "quantity": 1000}], "total quantity": 1, "profit": 100000}
        for date, sale in data.items():

            # If "Products" key can be found in each sale
            if "products" in sale:

                # For Looping to access every product in the list of dictionaries of "Products" key, and if any product matched with user_input, it will be added to results
                for p in sale["products"]:
                    if p.get("name") == user_input:
                        results.append((date, sale))
                        break       # To prevent duplicates of sale in find_result in case of duplicates of products in each sale
        
    # Return as list of tuples
    return results

# FUNCTION FOR SORTING LIST OF DICTIONARIES (COPY ORIGINAL LIST FIRST) OR DICT OF DICTIONARIES
def sort_dict(dict_key, data, reverse = False) -> list:
    # reverse: False = smallest first (top), True = largest first (top)

    # The function will sort for list of dict or dict of dicts
    if isinstance(data, list):
        for i in range(len(data)):
            for j in range(i+1, len(data)):
                
                # Access individual value to be compared from each key in the data
                a = data[i].get(dict_key)
                b = data[j].get(dict_key)

                # Handles whether a or b is an integer or float, which then if one of them is a missing value then it is transformed into appropriate data to be compared
                if isinstance(a, (int, float)) or isinstance(b, (int, float)):
                    a = a if isinstance(a, (int, float)) else float('inf')
                    b = b if isinstance(b, (int, float)) else float('inf')
                else:
                    a = a if isinstance(a, str) else "ZZZ"
                    b = b if isinstance(b, str) else "ZZZ"

                # The actual sorting, depending on reverse condition
                if (not reverse and a > b) or (reverse and a < b):
                    data[i], data[j] = data[j], data[i]

    elif isinstance(data, dict):
        data = list(data.items())
        for i in range(len(data)):
            for j in range(i+1, len(data)):
                
                # Access individual value to be compared from each key in the data
                a = data[i][1].get(dict_key)
                b = data[j][1].get(dict_key)

                # Handles whether a or b is an integer or float, which then if one of them is a missing value then it is transformed into appropriate data to be compared
                if isinstance(a, (int, float)) or isinstance(b, (int, float)):
                    a = a if isinstance(a, (int, float)) else float('inf')
                    b = b if isinstance(b, (int, float)) else float('inf')
                else:
                    a = a if isinstance(a, str) else "ZZZ"
                    b = b if isinstance(b, str) else "ZZZ"

                # The actual sorting, depending on reverse condition
                if (not reverse and a > b) or (reverse and a < b):
                    data[i], data[j] = data[j], data[i]
    else:
        raise TypeError("Data must be a list of dictionaries or dictionary of dictionaries.")
    
    # Return result as a list of dicts, or list of tuples for dict of dicts
    return data

# FUNCTION SORT SALES BY DATES
def sort_sales_by_date(data: dict) -> dict:
    return dict(sorted(data.items(), key=lambda x: x[0]))

# DISPLAY LIST OF PRODUCTS
def show_product_list(product_list: list):
    print("\n=== List of Products ===")
    print(f"{"ID":<3}| {"Name":<30}| {"Category":<15}| {"Stock":<10}| {"Price":>15}")
    print("-"*90)
            
    # Check if products do not exist
    if not product_list:
        print("There's no product.")

    else:
            
        # For Loop to display every product in the list of products, with safety check in case of data not existing
        for p in product_list:
            id = p.get("id", "N/A")
            id_display = f"{id:,}" if id != "N/A" else "N/A"            # Gives ID commas if not "N/A"
            
            name = p.get("name", "N/A")
            
            category = p.get("category", "N/A")
            
            stock = p.get("stock", "N/A")
            stock_display = f"{stock:,}" if stock != "N/A" else "N/A"   # Gives stock commas if not "N/A"

            price = p.get("price", "N/A")
            price_display = f"{price:,}" if price != "N/A" else "N/A"   # Gives price commas if not "N/A"
            print(f"{id_display:<3}| {name:<30}| {category:<15}| {stock_display:<10}| {price_display:>15}")

# DISPLAY DICT OF SALES
def show_sale_list(sale_list):
    print("\n=== List of Sales ===")
    print(f"{"Date":<15}| {"Product Sold":<40}| {"Total Quantity":<15}| {"Profit":>15}")
    print("-"*90)
    
    # Check if sales do not exist
    if not sale_list:
        print("There's no sales.")
    
    # For Dictionary of Dictionaries (Main Sales Record)
    elif isinstance(sale_list, dict):
        # For Loop to display every date (key) and sales (value) in the dictionary of dictionaries
        for date, sale in sale_list.items():

            total_quantity = sale.get("total quantity", "N/A")
            total_quantity_display = f"{total_quantity:,}" if isinstance(total_quantity, int) else "N/A"

            profit = sale.get("profit", "N/A")
            profit_display = f"{profit:,}" if isinstance(profit, int) else "N/A"

            # Making a list of products sold from each sales
            sale_product = sale.get("products", [])
            if sale_product:
                product_sold = ", ".join([f"{p.get("name", "N/A")} x{p.get("quantity", "N/A")}" for p in sale_product])
            else:
                product_sold = "N/A"

            # Printing other data from each sales
            print(f"{date:<15}| {product_sold:<40}| {total_quantity_display:<15}| {profit_display:>15}")
    
    # For List of Tuples (Sorting Results)
    elif isinstance(sale_list, list):
        # s is a tuple from dictionary.items(): ("date", "dict")
        for s in sale_list:
            date = s[0]
            
            total_quantity = s[1].get("total quantity", "N/A")
            total_quantity_display = f"{total_quantity:,}" if isinstance(total_quantity, int) else "N/A"

            profit = s[1].get("profit", "N/A")
            profit_display = f"{profit:,}" if isinstance(profit, int) else "N/A"

            # Making a list of products sold from each tuple. In dictionary, there is a "products" key which has value of list of dictionaries: [{name: x, quantity: y}]
            if "products" in s[1]:
                product_sold = ", ".join([f"{p.get("name", "N/A")} x{p.get("quantity", "N/A")}" for p in s[1]["products"]])
            else:
                product_sold = "N/A"

            print(f"{date:<15}| {product_sold:<40}| {total_quantity_display:<15}| {profit_display:>15}")       

# SHOW PRODUCT MENU
def show_product():
    try:
        # Looping for show product menu
        while True:
            print("\n=== Show Product Menu ===")
            print("1. Display all products")
            print("2. Display specific products")
            print("3. Back to main menu")
            choice = get_input("Please enter your option (1-3): ")
            if choice.isdigit():
                choice = int(choice)

            # Choice 1 = Display all products (Default or by sorting)
            if choice == 1:
                print("\n=== Display All Products ===")
                print("1. Default")
                print("2. Sorted")
                print("3. Back to show product menu")

                # While Looping for Display All Products Menu to get valid input
                while True:
                    choice = get_input("How do you want to display it? (1-3): ")

                    if choice.isdigit():
                        choice = int(choice)
                    
                    if isinstance(choice, int) and choice in [1, 2, 3]:
                        break
                    else:
                        print("Invalid input. Please enter a number 1-3.")

                # Choice 1 = Display all products by default list (no sorting)
                if choice == 1:
                    show_product_list(products)
                    continue

                # Choice 2 = Display all products by sorting
                elif choice == 2:
                        
                    # Display available choices of sorting
                    print("\n=== Display Sorted Products ===")
                    print("1. ID")
                    print("2. Name")
                    print("3. Category")
                    print("4. Stock")
                    print("5. Price")
                    print("6. Back to show product menu")   
                    
                    # While Looping to get valid input for sorting choices
                    while True:
                        choice = get_input(f"How do you want to sort them? (1-6): ")
                        
                        if choice.isdigit():
                            choice = int(choice)

                        if isinstance(choice, int) and choice in [1,2,3,4,5,6]:
                            break
                        else:
                            print(f"Invalid input. Please enter a number 1-6.")

                    # Choice 1 = ID
                    if choice == 1:
                        sort_type = "id"
                    
                    # Choice 2 = Name
                    elif choice == 2:
                        sort_type = "name"
                    
                    # Choice 3 = Category
                    elif choice == 3:
                        sort_type = "category"
                    
                    # Choice 4 = Stock
                    elif choice == 4:
                        sort_type = "stock"
                    
                    # Choice  5 = Price
                    elif choice == 5:
                        sort_type = "price"

                    # Choice 6 = Back to show product menu
                    elif choice == 6:
                        print("Returning to Show Product Menu...")
                        continue

                    # Sort list of products based on selected choice
                    products_copy = products.copy()                         # copy on products list for sorting
                    sort_dict(sort_type, products_copy)                     # sort the copy
                    show_product_list(products_copy)                        # display the sort result
                    continue
                        
                # Choice 3 = Back to show product menu
                elif choice == 3:
                    print("Returning to Show Product Menu...")
                    continue
            
            # Choice 2 = Display specific products
            elif choice == 2:

                # Display available choices based on keys in products
                print("\n=== Display Specific Products ===")
                print("1. ID")
                print("2. Name")
                print("3. Category")
                print("4. Stock")
                print("5. Price")
                print("6. Back to show product menu") 

                # While Looping for Display Specific Products Menu to get valid input
                while True:
                    choice = get_input(f"Display specific products based on? (1-6): ")

                    if choice.isdigit():
                        choice = int(choice)

                    if isinstance(choice, int) and choice in [1,2,3,4,5,6]:
                        break
                    else:
                        print(f"Invalid input. Please enter a number 1-6.")

                # Choice 1 = ID
                if choice == 1:
                    dict_key = "id"

                # Choice 2 = Name
                elif choice == 2:
                    dict_key = "name"

                # Choice 3 = Category
                elif choice == 3:
                    dict_key = "category"

                # Choice 4 = Stock
                elif choice == 4:
                    dict_key = "stock"
                
                # Choice 5 = Price
                elif choice == 5:
                    dict_key = "price"

                # Choice 6 = Back to show product menu
                elif choice == 6:
                    print("Returning to Show Product Menu...")
                    continue
                
                # Asks what the user wants to find based on selected choice
                user_input = get_input(f"What {dict_key} do you want to find? (or 'q' to cancel): ")
                user_input = int(user_input) if user_input.isdigit() else user_input.title()      # Turns user input to integer if digit, otherwise capitalize their every first letter
                
                # If user wants to cancel
                if user_input.lower() == "q":
                    print("Returning to Show Product Menu...")
                    continue
                
                find_results = [p for p in products if isinstance(p, dict) and p.get(dict_key, "N/A") == user_input]

                if not find_results:
                    print(f"Product {dict_key.title()}: {user_input} does not exist.")
                    continue
                else:
                    show_product_list(find_results)
                    continue
                        
            #  Choice 3 = Back to main menu
            elif choice == 3:
                print("Returning to Main Menu...")
                break
            else:
                print("Invalid input. Please enter a number 1-3.")
    except Exception as e:
        print("Error has occured for show product menu.", e)

# ADD PRODUCT MENU
def add_product():
    try:
        # Display list of products
        show_product_list(products)

        # Looping for add new product menu
        while True:
            print("\n=== Add Product Menu ===")
            print("1. Add a new product")
            print("2. Back to main menu")
            choice = get_input("Please enter your option (1-2): ")
            if choice.isdigit():
                choice = int(choice)

            # Choice 1 = Add a new product
            if choice == 1:

                # Name for new product
                while True:
                    name = get_input("Enter the new product name (or 'q' to cancel): ")
                    if name == "":
                        print("Invalid input. Please enter a name.")
                    else:
                        break

                # If user wants to cancel
                if name.lower() == "q":
                    print("Returning to Add Product Menu...")
                    continue
                
                # Function to find any matched name in list of products
                matches = find_dict("name", name.title(), products)

                # If entered new name was found in list of products
                if matches != []:
                    print(f"Product with name: {name.title()} already exist!")
                    continue
                
                # If entered new name was not found in list of products, it will be capitalized
                elif matches == []:
                    name = name.title()

                else:
                    raise ("Error has occured while trying to find whether input name has matching name in products list.")
                
                # The new product automatically has higher id than the highest id in list of products
                id = max(p["id"] for p in products) + 1

                # Category for new product 
                category = get_input("Enter the new product category (or 'q' to cancel): ")

                # If user wants to cancel
                if category.lower() == "q":
                    print("Returning to Add Product Menu...")
                    continue
                
                # Otherwise, it will capitalize it
                else:
                    category = category.title()

                # Stock for new product, making sure it has to be a number or cancelled by user
                while True:
                    stock = get_input("Enter the new product stock (or 'q' to cancel): ")
                    if stock.isdigit() or stock.lower() == "q":
                        break
                    else:
                        print("Invalid input. Stock has to be a number.")

                # If user wants to cancel
                if stock.lower() == "q":
                    print("Returning to Add Product Menu...")
                    continue

                # Otherwise, it will be turn into an integer
                elif stock.isdigit():
                    stock = int(stock)
                
                # Price for new product, making sure it has to be a number or cancelled by user
                while True:
                    price = get_input("Enter the new product price (or 'q' to cancel): ")
                    if price.isdigit() or price.lower() == "q":
                        break
                    else:
                        print("Invalid input. Price has to be a number.")
                
                # If user wants to cancel
                if price.lower() == "q":
                    print("Returning to Add Product Menu...")
                    continue

                # Otherwise, it will be turn into an integer
                elif price.isdigit():
                    price = int(price)
                
                # dictionary of new product
                new_product = {"id": id, "name": name, "category": category, "stock": stock, "price": price}

                # Display new product
                show_product_list([new_product])

                # Save feature before adding the product into the list of products
                while True:
                    save_choice = get_input("Save product? (yes/no): ")
                    if save_choice.lower() == "yes":
                        products.append(new_product)
                        sort_dict("id", products)                               # Making sure products is sorted by its ID
                        print(f"{name} added successfully!")
                        break
                    elif save_choice.lower() == "no":
                        print("Cancelled, product not added.")
                        break
                    else:
                        print("Invalid input. Please type yes or no.")
        
            # Choice 2 = Back to main menu
            elif choice == 2:
                print("Returning to Main Menu...")
                break
            
            else:
                print("Invalid input. Please enter a number 1-2.")
    
    except Exception as e:
        print("Error has occured for add product menu.", e)

# UPDATE PRODUCT MENU
def update_product():
    try:
        # Display list of products
        show_product_list(products)

        # Looping for update product menu
        while True:
            print("\n=== Update Product Menu ===")
            print("1. Modify an existing product")
            print("2. Back to main menu")

            choice = get_input("Please enter your option (1-2): ")
            if choice.isdigit():
                choice = int(choice)

            # Choice 1 = Modify an existing product
            if choice == 1:
                
                # While Loop to get valid input
                while True:
                    product_id = get_input("Enter the ID of product that want to be changed (or 'q' to cancel): ")
                    if product_id.isdigit() or product_id.lower() == "q":
                        break
                    else:
                        print("Invalid input. Please enter a number.")

                # If user wants to cancel
                if product_id.lower() == "q":
                    print("Returning to Update Product Menu...")
                    continue

                elif product_id.isdigit():
                    product_id = int(product_id)

                # Function to find if product ID can be found in list of products
                matches = find_dict("id", product_id, products)

                # If product with input ID was not found
                if matches == []:
                    print(f"Product with ID: {product_id} does not exist.")
                    continue

                # Otherwise, the product will be displayed
                elif matches != []:
                    show_product_list(matches)
                            
                # While Loop to get valid input for "Continue to update?" question
                while True:
                    confirm = get_input("Continue to update? (yes/no): ")
                    if confirm.lower() == "yes" or confirm.lower() == "no":
                        break
                    else:
                        print("Invalid input. Please type yes or no.")

                # Choice = no don't continue to update
                if confirm.lower() == "no":
                    print("Returning to Update Product Menu...")
                    continue

                # Choice = yes continue to update
                print("\n=== Product Info ===")
                print("1. ID")
                print("2. Name")
                print("3. Category")
                print("4. Stock")
                print("5. Price")

                # While Loop to ask which data to change
                while True:
                    data_to_change = get_input("What do you want to change? (1-5): ")
                    if data_to_change.isdigit():
                        data_to_change = int(data_to_change)

                    if data_to_change in [1, 2, 3, 4, 5]:
                        break
                    else:
                        print("Invalid input. Please enter a number 1-5.")

                # Data that wasn't chosen by default will be unchanged
                updated_id = None
                updated_name = None
                updated_category = None
                updated_stock = None
                updated_price = None

                # Choice = Update Product ID
                if data_to_change == 1:

                    # While Loop to get valid input
                    while True:
                        value = get_input("Enter new ID for product (or 'q' to cancel): ")
                        if value.isdigit():
                            value = int(value)

                        # Function to find if new product ID can be found in list of products
                        id_matches = find_dict("id", value, products)

                        # If product ID can be found
                        if isinstance(value, int) and id_matches != []:
                            print(f"Product with ID: {value} already exist! Please enter a new ID.")
                            continue
                        
                        # If product ID was not found or user wants to cancel
                        elif (isinstance(value, int) and id_matches == []) or (isinstance(value, str) and value.lower() == "q"):
                            break

                        else:
                            print("Invalid input. Please enter a number.")

                    # If user wants to cancel
                    if isinstance(value, str) and value.lower() == "q":
                        print("Returning to Update Product Menu...")
                        continue
                    
                    # If entered new ID was not found
                    elif isinstance(value, int) and id_matches == []:
                        updated_id = value

                # Choice = Update Product Name
                elif data_to_change == 2:

                    # While Loop to get valid input
                    while True:
                        value = get_input("Enter new name for product (or 'q' to cancel): ").title()
                        
                        # Function to find if new product name can be found in list of products
                        name_matches = find_dict("name", value, products)

                        # If product name can be found
                        if name_matches != []:
                            print(f"Product with name: {value} already exist! Please enter a new name.")
                            continue
                        
                        # If product name was not found or user wants to cancel
                        elif name_matches == [] or value.lower() == "q":
                            break

                        else:
                            print("Invalid input. Please enter a number.")

                    # If user wants to cancel
                    if value.lower() == "q":
                        print("Returning to Update Product Menu...")
                        continue

                    # If entered new name was not found
                    elif name_matches == []:
                        updated_name = value

                # Choice = Update Product Category
                elif data_to_change == 3:
                    value = get_input("Enter new category for product (or 'q' to cancel): ").title()

                    # If user wants to cancel
                    if value.lower() == "q":
                        print("Returning to Update Product Menu...")
                        continue

                    else:
                        updated_category = value

                # Choice = Update Product Stock
                elif data_to_change == 4:

                    # While Loop to get valid input
                    while True:
                        value = get_input("Enter new stock for product (or 'q' to cancel): ")
                        if value.isdigit():
                            value = int(value)

                        # If product stock is an integer or user wants to cancel
                        if isinstance(value, int) or (isinstance(value, str) and value.lower() == "q"):
                            break

                        else:
                            print("Invalid input. Please enter a number.")

                    # If user wants to cancel
                    if isinstance(value, str) and value.lower() == "q":
                        print("Returning to Update Product Menu...")
                        continue
                    
                    else:
                        updated_stock = value

                # Choice = Update Product Price
                elif data_to_change == 5:

                    # While Loop to get valid input
                    while True:
                        value = get_input("Enter new price for product (or 'q' to cancel): ")
                        if value.isdigit():
                            value = int(value)

                        # If product price is an integer or user wants to cancel
                        if isinstance(value, int) or (isinstance(value, str) and value.lower() == "q"):
                            break

                        else:
                            print("Invalid input. Please enter a number.")

                    # If user wants to cancel
                    if isinstance(value, str) and value.lower() == "q":
                        print("Returning to Update Product Menu...")
                        continue
                    
                    else:
                        updated_price = value
            
                # Apply changes for data chosen into a copy to be displayed
                dict_updated = matches[0].copy()

                if updated_id:
                    dict_updated["id"] = updated_id
                if updated_name:
                    dict_updated["name"] = updated_name
                if updated_category:
                    dict_updated["category"] = updated_category
                if updated_stock:
                    dict_updated["stock"] = updated_stock
                if updated_price:
                    dict_updated["price"] = updated_price
                
                # Display what the changes look like
                show_product_list([dict_updated])

                # While Loop to get valid input for "Save changes?" question
                while True:
                    save_choice = get_input("Save changes? (yes/no): ")
                    
                    # If yes, changes would be applied for real
                    if save_choice.lower() == "yes":
                        index = products.index(matches[0])
                        products[index].update(dict_updated)
                        sort_dict("id", products)                                       # Making sure products is sorted by its ID
                        print(f"\n{matches[0]["name"]} updated successfully!")
                        break

                    elif save_choice.lower() == "no":
                        print("Changes was discarded.")
                        break
                    
                    else:
                        print("Invalid input. Please type yes or no.")
            
            # Choice 2 = Back to main menu
            elif choice == 2:
                print("Returning to Main Menu...")
                break
            
            else:
                print("Invalid input. Please enter a number 1-2.")

    except Exception as e:
        print("Error has occured for update product menu.", e)
    
# DELETE PRODUCT MENU
def delete_product():
    try:
        # Display list of products
        show_product_list(products)

        # Looping for delete product menu
        while True:
            print("\n=== Delete Product Menu ===")
            print("1. Delete an existing product (ID)")
            print("2. Delete products based on category ")
            print("3. Back to main menu")
            choice = get_input("Please enter your option (1-3): ")
            if choice.isdigit():
                choice = int(choice)

            # Choice 1 = Delete an existing product by ID
            if choice == 1:
                
                # While Looping to get valid input for ID of product
                while True:
                    product_id = get_input("Enter the ID of product that want to be deleted (or 'q' to cancel): ")

                    if product_id.isdigit() or product_id == "q":
                        break
                    else:
                        print("Invalid input. Please enter a number.")

                # If user wants to cancel
                if product_id.lower() == "q":
                    print("Returning to Delete Product Menu...")
                    continue

                elif product_id.isdigit():
                    product_id = int(product_id)

                # Function to find if product ID can be found in list of products
                id_matches = find_dict("id", product_id, products)

                # If product ID was not found
                if id_matches == []:
                    print(f"Product with ID: {product_id} does not exist.")
                    continue                
                
                # If product ID was found
                elif id_matches != []:

                    # Display the dictionary of the product
                    show_product_list(id_matches)
                                    
                # While Loop to get valid input for "Continue to delete?" question
                while True:
                    confirm = get_input(f"Are you sure you want to delete {id_matches[0]["name"]} product? (yes/no): ")
                    
                    # Choice = yes continue to delete
                    if confirm.lower() == "yes":
                        products.remove(id_matches[0])
                        print("Product deleted successfully!")
                        break

                    # Choice = no don't continue to delete
                    elif confirm.lower() == "no":
                        print("Deletion is cancelled.")
                        break
                    # Choice = Invalid user input
                    else:
                        print("Invalid input. Please type yes or no.")
            
            # Choice 2 = Delete products by category
            elif choice == 2:

                # While Looping to get valid input for category of products
                while True:
                    product_category = get_input("Enter the category of products that want to be deleted (or 'q' to cancel): ").title()
                    if product_category == "":
                        print("Invalid input. Please enter a category.")
                    else:
                        break
                
                # If user wants to cancel
                if product_category.lower() == "q":
                    print("Returning to Delete Product Menu...")
                    continue

                # Function to find if product category can be found in list of products
                category_matches = find_dict("category", product_category, products)

                # If product category was not found
                if category_matches == []:
                    print(f"Product with Category: {product_category} does not exist.")
                    continue                
                
                # If product category was found
                elif category_matches != []:

                    # Display the dictionary of the products
                    show_product_list(category_matches)

                # While Loop to get valid input for "Continue to delete?" question
                while True:
                    confirm = get_input("Are you sure you want to delete these products? (yes/no): ")

                    # Choice = yes continue to delete
                    if confirm.lower() == "yes":
                        for c in category_matches:
                            products.remove(c)
                        print("Product(s) deleted successfully!")
                        break
                    # Choice = no don't continue to delete
                    elif confirm.lower() == "no":
                        print("Deletion is cancelled.")
                        break
                    # Choice = Invalid user input
                    else:
                        print("Invalid input. Please type yes or no.")

            # Choice 3 = Back to main menu
            elif choice == 3:
                print("Returning to Main Menu...")
                break
            
            else:
                print("Invalid input. Please enter a number 1-3.")

    except Exception as e:
        print("Error has occured for delete product menu.", e)

# SHOW SALE MENU
def show_sale():
    try:
        # Looping for show sale menu
        while True:
            print("\n=== Show Sale Menu ===")
            print("1. Display all sales")
            print("2. Display specific sales by date")
            print("3. Back to main menu")
            choice = get_input("Please enter your option (1-3): ")
            if choice.isdigit():
                choice = int(choice)

            # Choice 1 = Display all sales (Default or by sorting)
            if choice == 1:
                print("\n=== Display All Sales ===")
                print("1. Default")
                print("2. Sorted")
                print("3. Back to show sale menu")

                # While Looping for Display All Sales Menu to get valid input
                while True:
                    choice = get_input("How do you want to display it? (1-3): ")

                    if choice.isdigit():
                        choice = int(choice)
                    
                    if isinstance(choice, int) and choice in [1, 2, 3]:
                        break
                    else:
                        print("Invalid input. Please enter a number 1-3.")

                # Choice 1 = Display all sales by default list (no sorting)
                if choice == 1:
                    show_sale_list(sales)
                    continue

                # Choice 2 = Display all sales by sorting
                elif choice == 2:
                        
                    # Display available choices of sorting
                    print("\n=== Display Sorted Sales ===")
                    print("1. Total Quantity")
                    print("2. Profit")
                    print("3. Back to show sale menu")

                    # While Looping for display sorted sales menu to get valid input
                    while True:
                        choice = get_input("How do you want to sort them? (1-3): ")

                        if choice.isdigit():
                            choice = int(choice)
                        
                        if isinstance(choice, int) and choice in [1, 2, 3]:
                            break
                        else:
                            print("Invalid input. Please enter a number 1-3.")

                    # Choice 1 = Sort by total quantity
                    if choice == 1:
                        user_input = "total quantity"

                    # Choice 2 == Sort by profit
                    elif choice == 2:
                        user_input = "profit"

                    # Choice 3 = Back to show sale menu
                    elif choice == 3:
                        print("Returning to Show Sale Menu...")
                        continue
                    
                    # Sorting the sale list and display it
                    sort_result = sort_dict(user_input, sales)
                    show_sale_list(sort_result)
                    continue
                        
                # Choice 3 = Back to show sale menu
                elif choice == 3:
                    print("Returning to Show Sale Menu...")
                    continue
            
            # Choice 2 = Display specific sales by date
            elif choice == 2:
                
                # User input the date for sale
                date = add_date()

                # Empty find result dictionary for function display sale list
                find_results = {}

                # If user input date can be found in sales records, add it to the empty find result
                if date in sales:
                    find_results.update({date:sales[date]})
                    
                if find_results == {}:
                    print(f"Sale from {date} does not exist.")
                    continue
                elif find_results != {}:
                    show_sale_list(find_results)
                    continue
                        
            #  Choice 3 = Back to main menu
            elif choice == 3:
                print("Returning to Main Menu...")
                break

            else:
                print("Invalid input. Please enter a number 1-3.")
    except Exception as e:
        print("Error has occured for show sale menu.", e)

# ADD SALE MENU
def add_sale():
    try:
        global sales                # Making sure it's using the global sales variable

        # Display list of sales
        show_sale_list(sales)

        # Looping for add new sale menu
        while True:
            print("\n=== Add Sale Menu ===")
            print("1. Add a new sale")
            print("2. Back to main menu")
            choice = get_input("Please enter your option (1-2): ")
            if choice.isdigit():
                choice = int(choice)

            # Choice 1 = Add a new sale
            if choice == 1:

                # Date for new sale
                print("Please enter the date of the sale.")
                new_sale_date = add_date()

                # If entered date was found in sales list, it would be rejected
                if new_sale_date in sales:
                    print(f"Sales from {new_sale_date} already exist! Please consider updating the sale instead.")
                    continue

                # Empty list for new sale product
                new_sale_products = []
                new_sale_quantity = 0
                new_sale_profit = 0

                show_product_list(products)
                print(f"\nNow adding sale for {new_sale_date}...")

                # While Loop to assign products in new sale
                confirm = True
                while confirm == True:
                    id_product = get_input("Enter the ID of product sold: ")

                    # Making sure input ID is a number
                    if id_product.isdigit():
                        id_product = int(id_product)
                    else:
                        print("Invalid input. Please enter a number.")
                        continue
                    
                    # Accessing the data of product with input ID
                    product_result = find_dict("id", id_product, products)

                    # If product with input does not exist
                    if not product_result:
                        print(f"Product with ID: {id_product} does not exist.")
                        continue

                    # Making sure the product does not exist in current session of adding new sale
                    current_session_product_result = find_dict("name", product_result[0].get("name"), new_sale_products)
                    if current_session_product_result != []:
                        print(f"Product {current_session_product_result[0]["name"]} already exist in current session. Please consider updating the sale later instead.")
                        continue
                            
                    # If the product exist, new loop for valid input for quantity of product
                    while True:
                        quantity_product = get_input(f"Enter the quantity of {product_result[0].get("name")} sold: ")
                        if quantity_product.isdigit():
                            quantity_product = int(quantity_product)
                            break
                        else:
                            print("Invalid input. Please enter a number.")
                    
                    # Added the product and its quantity to list of new sale products
                    new_sale_products.append({"name": product_result[0].get("name"), "quantity": quantity_product})

                    # Added the quantity to total quantity
                    new_sale_quantity += quantity_product

                    # Added the product profit to total profit
                    try:
                        new_sale_profit += (quantity_product*product_result[0].get("price"))
                    except TypeError as e:
                        print("Product has missing price!", e)

                    # Display the quantity and product added
                    print(f"Product {product_result[0].get("name")} x{quantity_product} has been added.")

                    # Asks if user want to add another product
                    while True:
                        confirm = get_input("Is there any more product that want to be added? (yes/no): ")
                        if confirm.lower() == "yes":
                            confirm = True
                            break
                        elif confirm.lower() == "no":
                            confirm = False
                            break
                        else:
                            print("Invalid input.")
                
                # Display new added sale
                new_sale = {new_sale_date: {"products": new_sale_products, "total quantity": new_sale_quantity, "profit": new_sale_profit}}
                show_sale_list(new_sale)

                # Save feature before adding the new sale into the list of sales
                while True:
                    save_choice = get_input("Save the sale? (yes/no): ")
                    if save_choice.lower() == "yes":
                        sales.update(new_sale)
                        sales = sort_sales_by_date(sales)                           # Making sure the sales is sorted after addition
                        print(f"Sale {new_sale_date} added successfully!")
                        break
                        
                    elif save_choice.lower() == "no":
                        print("Cancelled, sale not added.")
                        break
                    else:
                        print("Invalid input. Please type yes or no.")
        
            # Choice 2 = Back to main menu
            elif choice == 2:
                print("Returning to Main Menu...")
                break
            
            else:
                print("Invalid input. Please enter a number 1-2.")
    
    except Exception as e:
        print("Error has occured for add sale menu.", e)

# UPDATE SALE MENU
def update_sale():
    try:
        global sales

        # Display list of sales
        show_sale_list(sales)

        # Looping for update sale menu
        while True:
            print("\n=== Update Sale Menu ===")
            print("1. Modify an existing sale")
            print("2. Back to main menu")

            choice = get_input("Please enter your option (1-2): ")
            if choice.isdigit():
                choice = int(choice)

            # Choice 1 = Modify an existing sale
            if choice == 1:
                
                # User need to input date of sale
                print("Please enter the date of the sale that want to be changed.")
                sale_date = add_date()

                # If entered date was not found in sales list, it would be rejected
                if sale_date not in sales:
                    print(f"Sale from {sale_date} does not exist.")
                    continue
                
                else:
                    # Empty find result dictionary for function display sale list
                    find_results = {}

                    # Add date sale into the empty dict
                    find_results.update({sale_date:sales[sale_date]})
                    
                    # Display sale
                    show_sale_list(find_results)
                
                # While Loop to get valid input for "Continue to update?" question
                while True:
                    confirm = get_input("Continue to update? (yes/no): ")
                    if confirm.lower() == "yes" or confirm.lower() == "no":
                        break
                    else:
                        print("Invalid input. Please type yes or no.")

                # Choice = no don't continue to update
                if confirm.lower() == "no":
                    print("Returning to Update Sale Menu...")
                    continue

                # Choice = yes continue to update
                # Empty list for new sale product
                sale_products = []
                sale_quantity = 0
                sale_profit = 0

                show_product_list(products)
                print(f"\nNow updating sale for {sale_date}...")

                # While Loop to assign products
                confirm = True
                while confirm == True:
                    id_product = get_input("Enter the ID of product sold: ")

                    # Making sure input ID is a number
                    if id_product.isdigit():
                        id_product = int(id_product)
                    else:
                        print("Invalid input. Please enter a number.")
                        continue
                    
                    # Accessing the data of product with input ID
                    product_result = find_dict("id", id_product, products)

                    # If product with input does not exist
                    if not product_result:
                        print(f"Product with ID: {id_product} does not exist.")
                        continue

                    # Making sure the product does not exist in current session of updating sale
                    current_session_product_result = find_dict("name", product_result[0].get("name"), sale_products)
                    if current_session_product_result != []:
                        print(f"Product {current_session_product_result[0]["name"]} already exist in current session. Please consider updating the sale later instead.")
                        continue
                            
                    # If the product exist, new loop for valid input for quantity of product
                    while True:
                        quantity_product = get_input(f"Enter the quantity of {product_result[0].get("name")} sold: ")
                        if quantity_product.isdigit():
                            quantity_product = int(quantity_product)
                            break
                        else:
                            print("Invalid input. Please enter a number.")
                    
                    # Added the product and its quantity to list of new sale products
                    sale_products.append({"name": product_result[0].get("name"), "quantity": quantity_product})

                    # Added the quantity to total quantity
                    sale_quantity += quantity_product

                    # Added the product profit to total profit
                    try:
                        sale_profit += (quantity_product*product_result[0].get("price"))
                    except TypeError as e:
                        print("Product has missing price!", e)

                    # Display the quantity and product added
                    print(f"Product {product_result[0].get("name")} x{quantity_product} has been added.")

                    # Asks if user want to add another product
                    while True:
                        confirm = get_input("Is there any more product that want to be added? (yes/no): ")
                        if confirm.lower() == "yes":
                            confirm = True
                            break
                        elif confirm.lower() == "no":
                            confirm = False
                            break
                        else:
                            print("Invalid input.")
                
                # Display new added sale
                updated_sale = {sale_date: {"products": sale_products, "total quantity": sale_quantity, "profit": sale_profit}}
                show_sale_list(updated_sale)

                # Save feature before adding the new sale into the list of sales
                while True:
                    save_choice = get_input("Save the sale? (yes/no): ")
                    if save_choice.lower() == "yes":
                        sales.update(updated_sale)
                        print(f"Sale {sale_date} updated successfully!")
                        break
                        
                    elif save_choice.lower() == "no":
                        print("Cancelled, sale not updated.")
                        break
                    else:
                        print("Invalid input. Please type yes or no.")
            
            # Choice 2 = Back to main menu
            elif choice == 2:
                print("Returning to Main Menu...")
                break
            
            else:
                print("Invalid input. Please enter a number 1-2.")

    except Exception as e:
        print("Error has occured for update sale menu.", e)

# DELETE SALE MENU
def delete_sale():
    try:
        # Display list of sales
        show_sale_list(sales)

        # Looping for delete sale menu
        while True:
            print("\n=== Delete Sale Menu ===")
            print("1. Delete an existing sale")
            print("2. Back to main menu")
            choice = get_input("Please enter your option (1-2): ")
            if choice.isdigit():
                choice = int(choice)

            # Choice 1 = Delete an existing sale by date
            if choice == 1:
                
                # User need to input date of sale
                print("Please enter the date of the sale that want to be changed.")
                sale_date = add_date()

                # If entered date was not found in sales list, it would be rejected
                if sale_date not in sales:
                    print(f"Sale from {sale_date} does not exist.")
                    continue
                
                else:
                    # Empty find result dictionary for function display sale list
                    find_results = {}

                    # Add date sale into the empty dict
                    find_results.update({sale_date:sales[sale_date]})
                    
                    # Display sale
                    show_sale_list(find_results)
                
                # While Loop to get valid input for "Continue to delete?" question
                while True:
                    confirm = get_input(f"Are you sure you want to delete this sale? (yes/no): ")
                    if confirm.lower() == "yes" or confirm.lower() == "no":
                        break
                    else:
                        print("Invalid input. Please type yes or no.")

                # Choice = no don't continue to delete
                if confirm.lower() == "no":
                    print("Deletion is cancelled.")
                    continue

                # Choice = yes continue to delete
                elif confirm.lower() == "yes":
                    sales.pop(sale_date)
                    print("Sale deleted successfully!")
                    
            # Choice 2 = Back to main menu
            elif choice == 2:
                print("Returning to Main Menu...")
                break
            
            else:
                print("Invalid input. Please enter a number 1-3.")

    except Exception as e:
        print("Error has occured for delete sale menu.", e)

# MAIN MENU
def main_menu():
    try:
        while True:
            print("\n=== Store Menu ===")
            print("1. Show Product Menu")
            print("2. Add Product Menu")
            print("3. Update Product Menu")
            print("4. Delete Product Menu")
            print("5. Show Sale Menu")
            print("6. Add Sale Menu")
            print("7. Update Sale Menu")
            print("8. Delete Sale Menu")
            print("9. Exit program")
            

            choice = get_input("Enter choice (1-9): ")
            if choice.isdigit():
                choice = int(choice)

            if choice == 1:
                show_product()
            elif choice == 2:
                add_product()
            elif choice == 3:
                update_product()
            elif choice == 4:
                delete_product()
            elif choice == 5:
                show_sale()
            elif choice == 6:
                add_sale()
            elif choice == 7:
                update_sale()
            elif choice == 8:
                delete_sale()
            elif choice == 9:
                print("Exiting program. Goodbye!")
                break
            else:
                print("Invalid input. Please enter a number 1-9.")
    except Exception as e:
        print("Error has occured while diplaying the main menu.", e)

# Run program
main_menu()
