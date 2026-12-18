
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

while True:
    wing = input("Enter wing (A/B) or done to finish: ")

    if wing.lower() == "done":
        break

    flat = input("Enter flat number: ")
    owner = input("Enter owner name: ")
    due = int(input("Enter pending due amount: "))

    add_flat(register, wing, flat, owner, due)

record_payment(register, "A", "101", "January", 2000)
record_payment(register, "A", "101", "February", 2000)
record_payment(register, "A", "102", "January", 1500)
record_payment(register, "B", "201", "January", 2500)
record_payment(register, "C", "301", "January", 1000)

print("\n===== SOCIETY REGISTER =====")

for wing in register:
    print("\nWing:", wing)

    for flat in register[wing]:
        print("Flat:", flat,
              "| Owner:", register[wing][flat]["owner"],
              "| Due: ₹", register[wing][flat]["due"])

        if "payments" in register[wing][flat]:
            print("Payments:", register[wing][flat]["payments"])
