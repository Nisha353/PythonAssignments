Zander = int(input("Enter the length of the zander in centimeter: "))
centimeter_less = 42 - Zander
if Zander >= 42:
    print(f"you can keep the fish")
if Zander < 42:
    print(f"Release the fish back to lake. It is {centimeter_less} short the expected limit")
