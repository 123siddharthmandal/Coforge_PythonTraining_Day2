import math

# ------------------------------
# 1. Area and Perimeter Functions
# ------------------------------

def square():
    side = float(input("Enter side of square: "))
    area = side * side
    perimeter = 4 * side
    print("Area of Square =", area)
    print("Perimeter of Square =", perimeter)


def circle():
    radius = float(input("Enter radius of circle: "))
    area = math.pi * radius * radius
    perimeter = 2 * math.pi * radius
    print("Area of Circle =", area)
    print("Circumference of Circle =", perimeter)


def triangle():
    base = float(input("Enter base of triangle: "))
    height = float(input("Enter height of triangle: "))
    side1 = float(input("Enter first side: "))
    side2 = float(input("Enter second side: "))
    side3 = float(input("Enter third side: "))

    area = 0.5 * base * height
    perimeter = side1 + side2 + side3

    print("Area of Triangle =", area)
    print("Perimeter of Triangle =", perimeter)


# ----------------------------------------
# 2. Surface Area and Volume Functions
# ----------------------------------------

def cube():
    side = float(input("Enter side of cube: "))
    surface_area = 6 * side * side
    volume = side ** 3

    print("Surface Area of Cube =", surface_area)
    print("Volume of Cube =", volume)


def cylinder():
    radius = float(input("Enter radius of cylinder: "))
    height = float(input("Enter height of cylinder: "))

    surface_area = 2 * math.pi * radius * (radius + height)
    volume = math.pi * radius * radius * height

    print("Surface Area of Cylinder =", surface_area)
    print("Volume of Cylinder =", volume)


def cone():
    radius = float(input("Enter radius of cone: "))
    height = float(input("Enter height of cone: "))

    slant_height = math.sqrt(radius ** 2 + height ** 2)

    surface_area = math.pi * radius * (radius + slant_height)
    volume = (1 / 3) * math.pi * radius * radius * height

    print("Surface Area of Cone =", surface_area)
    print("Volume of Cone =", volume)


def cuboid():
    length = float(input("Enter length: "))
    breadth = float(input("Enter breadth: "))
    height = float(input("Enter height: "))

    surface_area = 2 * (length * breadth + breadth * height + length * height)
    volume = length * breadth * height

    print("Surface Area of Cuboid =", surface_area)
    print("Volume of Cuboid =", volume)


# ------------------------------
# Main Menu
# ------------------------------

while True:

    print("\n----- MENU -----")
    print("1. Square")
    print("2. Circle")
    print("3. Triangle")
    print("4. Cube")
    print("5. Cylinder")
    print("6. Cone")
    print("7. Cuboid")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        square()

    elif choice == 2:
        circle()

    elif choice == 3:
        triangle()

    elif choice == 4:
        cube()

    elif choice == 5:
        cylinder()

    elif choice == 6:
        cone()

    elif choice == 7:
        cuboid()

    elif choice == 8:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice")