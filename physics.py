
# FIVE BASIC PHYSICS FORMULAS
# 100 LEVEL ASSIGNMENT
# Language: Python

print("===================================")
print("     PHYSICS FORMULA CALCULATOR")
print("===================================")

print("\nSelect a formula to calculate:")
print("1. Speed")
print("2. Force")
print("3. Work Done")
print("4. Density")
print("5. Kinetic Energy")

choice = int(input("\nEnter your choice (1-5): "))

if choice == 1:
    # Speed = Distance / Time
    distance = float(input("Enter distance (metres): "))
    time = float(input("Enter time (seconds): "))

    if time > 0:
        speed = distance / time
        print("Speed =", speed, "m/s")
    else:
        print("Time must be greater than zero.")

elif choice == 2:
    # Force = Mass x Acceleration
    mass = float(input("Enter mass (kg): "))
    acceleration = float(input("Enter acceleration (m/s²): "))

    force = mass * acceleration
    print("Force =", force, "Newtons")

elif choice == 3:
    # Work Done = Force x Distance
    force = float(input("Enter force (Newtons): "))
    distance = float(input("Enter distance (metres): "))

    work = force * distance
    print("Work Done =", work, "Joules")

elif choice == 4:
    # Density = Mass / Volume
    mass = float(input("Enter mass (kg): "))
    volume = float(input("Enter volume (m³): "))

    if volume > 0:
        density = mass / volume
        print("Density =", density, "kg/m³")
    else:
        print("Volume must be greater than zero.")

elif choice == 5:
    # Kinetic Energy = 1/2 x Mass x Velocity²
    mass = float(input("Enter mass (kg): "))
    velocity = float(input("Enter velocity (m/s): "))

    kinetic_energy = 0.5 * mass * velocity ** 2
    print("Kinetic Energy =", kinetic_energy, "Joules")

else:
    print("Invalid choice! Please select 1-5.")

print("\nThank you for using the Physics Calculator.")
