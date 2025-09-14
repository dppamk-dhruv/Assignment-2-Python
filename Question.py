class Car:
    def __init__(self, brand, model, price, fuel, transmission, color):
        self.brand = brand
        self.model = model
        self.price = price
        self.fuel = fuel
        self.transmission = transmission
        self.color = color

    def showDetails(self):
        print(f"Brand - {self.brand}\nModel - {self.model}\nPrice - {self.price}\nFuel - {self.fuel}\nTransmission - {self.transmission}\nColor - {self.color}\n")

#car1 = Car("Monto", "x", 200000, "simple", "EV", "", "blue")
#car1.showDetails()
class CarShowRoom:
    def __init__(self):
        self.obj = {}
        
    def buyCar(self, car):
        self.obj[car.model.lower()] = car
        print(f"Car {car.model} added to the inventory.")

    def viewAvailableCars(self):
        if not self.obj:
            print("No car available currently in showroom.")
            return
        print("\n----Available Cars-------")
        for car in self.obj.values():
            print(f"- {car.brand} {car.model}")
        print("-" * 20)

    def displayCarDetails(self, model):
        try:
            car = self.obj[model.lower()]
            print("\n---CAr Details----")
            print(car.showDetails())
            print("-" * 20)
        except KeyError:
            print(f"Error: Car with model '{model}' not found in the inventory.")

    def sellCar(self, model):
        try:
            car_to_sell = self.obj.pop(model.lower())
            print(f"Car '{car_to_sell.brand} {car_to_sell.model}' has been sold and removed from the inventory.")
        except KeyError:
            print(f"Error: Car with model '{model}' not found. Carnot be sold.")

class User:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

showroom = CarShowRoom()
showroom.buyCar(Car("Honda", "Civic", 25000.00, "Petrol", "Automatic", "Blue"))
showroom.buyCar(Car("Ford", "Mustang", 60000.00, "Petrol", "Manual", "Red"))
showroom.buyCar(Car("Tesla", "Model 3", 45000.00, "Electric", "Automatic", "White"))
showroom.buyCar(Car("Toyota", "Camry", 30000.00, "Hybrid", "Automatic", "Silver"))

username = input("\nEnter your name: ")
while True:
    try:
        userSalary = float(input("Enter your annual salary: "))
        if userSalary < 0:
            raise ValueError
        break
    except ValueError:
        print("Invalid salary. Please enter a positive number.")

user = User(username, userSalary)
print(f"Welcome {user.name}")

while True:
    print("\n--- Menu ---")
    print("1. View Available Cars")
    print("2. Display Car Details")
    print("3. Sell a Car (Manager Only)")
    print("4. Add a New Car (Manager Only)")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        showroom.viewAvailableCars()
    elif choice == '2':
        try:
            if user.salary < 100000:
                raise AccessDeniedError("Access denied: Salary is less than $1,00,000.")
                model = input("Enter the model name of the car you want to see details for: ")
            showroom.displayCarDetails(model)
        except AccessDeniedError as e:
            print(f"Error: {e}")
    elif choice == '3':
        model = input("Enter the model name of the car to sell: ")
        showroom.sellCar(model)
    elif choice == '4':
        make = input("Enter the make: ")
        model = input("Enter the model: ")
        price = float(input("Enter the price: "))
        fuel = input("Enter the fuel type: ")
        transmission = input("Enter the transmission type: ")
        color = input("Enter the color: ")
        new_car = Car(make, model, price, fuel, transmission, color)
        showroom.buyCar(new_car)
    elif choice == '5':
        print("Exiting the system. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
    
    
