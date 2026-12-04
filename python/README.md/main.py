print("===== HOSPITAL BILLING SYSTEM =====")

patient_name = input("Enter patient name: ")
age = int(input("Enter patient age: "))

consultation_fee = float(input("Enter consultation fee: "))
test_charges = float(input("Enter test charges: "))
medicine_charges = float(input("Enter medicine charges: "))

total_bill = consultation_fee + test_charges + medicine_charges

if age < 18:
    patient_type = "Child Patient"
elif age >= 60:
    patient_type = "Senior Citizen"
else:
    patient_type = "Adult Patient"

print("\n===== PATIENT BILL =====")
print("Patient Name:", patient_name)
print("Age:", age)
print("Patient Type:", patient_type)
print("Consultation Fee:", consultation_fee)
print("Test Charges:", test_charges)
print("Medicine Charges:", medicine_charges)
print("Total Bill:", total_bill)

print("\nThank you for visiting our hospital!")