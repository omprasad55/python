class Car:
    def __init__(self, model, year, color, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def drive(self):
        print(f"You drive the car {self.model}")

    def stop(self):
        print(f"You stop the car {self.model}")

# Function to convert input like "yes"/"no" into Boolean
def str_to_bool(s):
    return s.lower() in ['yes', 'y', 'true', '1']

# Get number of cars from user
n = int(input("How many cars do you want to enter? "))

# Create a list to store car objects
cars = []

# Loop to take car details
for i in range(n):
    print(f"\nEnter details for car #{i+1}")
    model = input("Model: ")
    year = int(input("Year: "))
    color = input("Color: ")
    for_sale_input = input("Is it for sale? (yes/no): ")
    for_sale = str_to_bool(for_sale_input)

    car = Car(model, year, color, for_sale)
    cars.append(car)

# Example usage
print("\n--- All Cars ---")
for idx, car in enumerate(cars):
    print(f"\nCar #{idx+1}")
    print(f"Model:{car.year}, {car.color} {car.model}")
    print(f"For Sale: {car.for_sale}")
    car.drive()
    car.stop()
