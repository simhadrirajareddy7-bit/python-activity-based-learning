
# Retail Billing with Multiple Discount Rules

products = []

print("===== RETAIL BILLING SYSTEM =====")

n = int(input("Enter number of products: "))

if n <= 0:
    print("Invalid number of products")

else:
    for i in range(n):

        print("\nEnter details of Product", i + 1)

        name = input("Enter product name: ")
        category = input("Enter category (electronics/clothing/stationery/grocery): ").lower()
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price per item: "))

        if quantity <= 0 or price < 0:
            print("Invalid product details")
            break

        if category == "electronics":
            tax_rate = 18

        elif category == "clothing":
            tax_rate = 5

        elif category == "stationery":
            tax_rate = 5

        elif category == "grocery":
            tax_rate = 0

        else:
            print("Invalid category")
            break

        products.append((name, category, quantity, price, tax_rate))

    else:
        subtotal = 0

        for product in products:
            name, category, quantity, price, tax_rate = product
            subtotal += quantity * price

        if subtotal >= 1000:
            discount = min(subtotal * 0.10, 500)
        else:
            discount = 0

        discount_rate = 0

        if subtotal > 0:
            discount_rate = discount / subtotal

        total_tax = 0

        print("\n========== ITEMIZED INVOICE ==========")

        for product in products:

            name, category, quantity, price, tax_rate = product

            item_total = quantity * price

            item_discount = item_total * discount_rate

            discounted_amount = item_total - item_discount

            tax = discounted_amount * tax_rate / 100

            total_tax += tax

            print("\nProduct:", name)
            print("Category:", category)
            print("Quantity:", quantity)
            print("Price: Rs.", price)
            print("Item Total: Rs.", round(item_total, 2))
            print("Discount: Rs.", round(item_discount, 2))
            print("Tax:", tax_rate, "%")
            print("Tax Amount: Rs.", round(tax, 2))

        final_amount = subtotal - discount + total_tax

        print("\n========== FINAL BILL ==========")
        print("Subtotal: Rs.", round(subtotal, 2))
        print("Total Discount: Rs.", round(discount, 2))
        print("Total GST: Rs.", round(total_tax, 2))
        print("Final Amount: Rs.", round(final_amount, 2))

        print("\nThank you for shopping!")
