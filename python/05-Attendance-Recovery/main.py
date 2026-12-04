
# Attendance Recovery Computation

print("===== ATTENDANCE RECOVERY SYSTEM =====")

attended = int(input("Enter classes attended: "))
total = int(input("Enter total classes conducted: "))

if total <= 0 or attended < 0 or attended > total:

    print("Invalid attendance details")

else:

    percentage = (attended / total) * 100

    print("\n===== CURRENT ATTENDANCE =====")
    print("Classes Attended:", attended)
    print("Total Classes:", total)
    print("Current Attendance:", round(percentage, 2), "%")

    required_percentage = 75

    if percentage >= required_percentage:

        print("\nYou are already eligible for 75% attendance.")
        print("Additional Classes Required: 0")

    else:

        future = 0

        while ((attended + future) / (total + future)) * 100 < required_percentage:

            future = future + 1

        print("\n===== ATTENDANCE RECOVERY =====")
        print("Required Attendance:", required_percentage, "%")
        print("Consecutive Classes Required:", future)

        final_percentage = ((attended + future) / (total + future)) * 100

        print("Attendance After Recovery:", round(final_percentage, 2), "%")

        print("\nAttend all the required consecutive classes.")
