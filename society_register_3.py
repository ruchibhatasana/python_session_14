
def add_flat(register, wing, flat, owner, due):
    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        "owner": owner,
        "due": due
    }


def record_payment(register, wing, flat, month, amount):
    if wing not in register or flat not in register[wing]:
        print("Flat not found")
    else:
        if "payments" not in register[wing][flat]:
            register[wing][flat]["payments"] = {}

        register[wing][flat]["payments"][month] = amount


register = {}

# Add 6 flats
add_flat(register, "A", "101", "Rahul", 2000)
add_flat(register, "A", "102", "Priya", 1500)
add_flat(register, "A", "103", "Mehul", 0)
add_flat(register, "B", "201", "Neha", 2500)
add_flat(register, "B", "202", "Amit", 1000)
add_flat(register, "B", "203", "Riya", 500)

# Record 5 payments
record_payment(register, "A", "101", "January", 2000)
record_payment(register, "A", "101", "February", 2000)
record_payment(register, "A", "102", "January", 1500)
record_payment(register, "B", "201", "January", 2500)
record_payment(register, "C", "301", "January", 1000)

# Society report
print("\n===== SOCIETY PAYMENT REPORT =====")

society_outstanding = 0

for wing, flats in register.items():
    total_dues = 0
    total_paid = 0

    print("\nWing:", wing)

    for flat, details in flats.items():
        print("Flat:", flat, "| Owner:", details["owner"],
              "| Due: ₹", details["due"])

        total_dues += details["due"]

        if "payments" in details:
            total_paid += sum(details["payments"].values())

    outstanding = total_dues - total_paid
    society_outstanding += outstanding

    print("Total Dues: ₹", total_dues)
    print("Total Paid: ₹", total_paid)
    print("Outstanding: ₹", outstanding)

print("\nTotal Outstanding for Society: ₹", society_outstanding)
