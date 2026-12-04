
# Warehouse Inventory Reconciliation

print("===== WAREHOUSE INVENTORY SYSTEM =====")

n = int(input("Enter number of products: "))

if n <= 0:

    print("Invalid number of products")

else:

    inventory = []

    for i in range(n):

        print("\n===== PRODUCT", i + 1, "=====")

        name = input("Enter product name: ")

        opening = int(input("Enter opening stock: "))
        incoming = int(input("Enter incoming quantity: "))
        dispatched = int(input("Enter dispatched quantity: "))
        actual_closing = int(input("Enter actual closing stock: "))
        target_stock = int(input("Enter target stock: "))

        if (opening < 0 or incoming < 0 or
            dispatched < 0 or actual_closing < 0 or
            target_stock < 0):

            print("Invalid stock quantity")
            continue

        available_stock = opening + incoming

        if dispatched > available_stock:

            print("Invalid dispatch: insufficient available stock")
            continue

        expected_closing = available_stock - dispatched

        discrepancy = actual_closing - expected_closing

        replenishment = max(0, target_stock - actual_closing)

        if discrepancy == 0:
            status = "Matched"

        elif discrepancy < 0:
            status = "Stock Shortage"

        else:
            status = "Stock Surplus"

        inventory.append([
            name,
            opening,
            incoming,
            dispatched,
            expected_closing,
            actual_closing,
            discrepancy,
            replenishment,
            status
        ])

    print("\n===== INVENTORY RECONCILIATION REPORT =====")

    total_expected = 0
    total_actual = 0
    total_replenishment = 0

    for item in inventory:

        name = item[0]
        opening = item[1]
        incoming = item[2]
        dispatched = item[3]
        expected = item[4]
        actual = item[5]
        discrepancy = item[6]
        replenishment = item[7]
        status = item[8]

        print("\nProduct:", name)
        print("Opening Stock:", opening)
        print("Incoming Stock:", incoming)
        print("Dispatched Stock:", dispatched)
        print("Expected Closing Stock:", expected)
        print("Actual Closing Stock:", actual)
        print("Discrepancy:", discrepancy)
        print("Status:", status)
        print("Replenishment Required:", replenishment)

        total_expected += expected
        total_actual += actual
        total_replenishment += replenishment

    print("\n===== FINAL SUMMARY =====")

    print("Total Expected Stock:", total_expected)
    print("Total Actual Stock:", total_actual)
    print("Total Stock Difference:", total_actual - total_expected)
    print("Total Replenishment Required:", total_replenishment)

    print("Products Processed:", len(inventory))

    print("\nInventory Reconciliation Completed!")
