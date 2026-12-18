def add_flat(register, wing, flat, owner, due):
    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        'owner': owner,
        'due': due
    }


register = {}

while True:
    wing = input("Enter wing (A/B) or done to finish: ")

    if wing.lower() == "done":
        break

    flat = input("Enter flat number: ")
    owner = input("Enter owner name: ")
    due = int(input("Enter pending due amount: "))

    add_flat(register, wing, flat, owner, due)

print("\n===== SOCIETY REGISTER =====")

for wing in register:
    print("\nWing:", wing)

    for flat in register[wing]:
        print("Flat:", flat,
              "| Owner:", register[wing][flat]['owner'],
              "| Due: ₹", register[wing][flat]['due'])