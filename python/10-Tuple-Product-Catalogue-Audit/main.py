
# Tuple-Based Product Catalogue Audit
# Case Study 49

print("========================================")
print("       PRODUCT CATALOGUE AUDIT")
print("========================================")

products = []
product_ids = []

total_inventory_value = 0
valid_records = 0
invalid_records = 0

number_of_products = int(input("Enter number of products: "))

if number_of_products <= 0:
    print("Number of products must be greater than zero.")

else:

    for i in range(number_of_products):

        print("\nEnter details for Product", i + 1)

        product_id = input("Enter Product ID: ").strip()

        try:
            price = float(input("Enter Product Price: "))
            stock = int(input("Enter Stock Quantity: "))

            # Validate product ID
            if product_id == "":
                print("Invalid record: Product ID cannot be empty.")
                invalid_records += 1
                continue

            # Check duplicate product ID
            if product_id in product_ids:
                print("Invalid record: Duplicate Product ID.")
                invalid_records += 1
                continue

            # Validate price and stock
            if price <= 0 or stock < 0:
                print("Invalid record: Price or stock quantity.")
                invalid_records += 1
                continue

            # Store product details as a tuple
            product = (product_id, price, stock)

            products.append(product)
            product_ids.append(product_id)

            valid_records += 1

        except ValueError:
            print("Invalid input: Enter numeric price and stock.")
            invalid_records += 1

    # Read replenishment settings
    print("\n====== REPLENISHMENT SETTINGS ======")

    try:
        reorder_level = int(input("Enter reorder level: "))
        target_stock = int(input("Enter target stock quantity: "))

        if reorder_level < 0 or target_stock < 0:
            print("Reorder level and target stock cannot be negative.")

        elif target_stock < reorder_level:
            print("Target stock must not be below reorder level.")

        else:

            print("\n========== PRODUCT AUDIT REPORT ==========")

            print("Product ID\tPrice\tStock\tInventory Value")

            for product in products:

                product_id, price, stock = product

                inventory_value = price * stock

                total_inventory_value += inventory_value

                print(
                    product_id,
                    "\t\t",
                    price,
                    "\t",
                    stock,
                    "\t",
                    round(inventory_value, 2)
                )

            print("\nTotal Valid Products:", valid_records)
            print("Total Invalid Records:", invalid_records)

            print(
                "\nTotal Inventory Value: Rs.",
                round(total_inventory_value, 2)
            )

            # Identify products requiring replenishment
            print("\n====== REPLENISHMENT REPORT ======")

            replenishment_found = False

            for product in products:

                product_id, price, stock = product

                if stock <= reorder_level:

                    replenishment_quantity = target_stock - stock

                    print("\nProduct ID:", product_id)
                    print("Current Stock:", stock)
                    print(
                        "Replenishment Required:",
                        replenishment_quantity
                    )

                    replenishment_found = True

            if not replenishment_found:
                print("No products require replenishment.")

            print("\n========================================")
            print("          AUDIT COMPLETED")
            print("========================================")

    except ValueError:
        print("Invalid input for replenishment settings.")
