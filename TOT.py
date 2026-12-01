class Toy:
    def __init__(self, name, age_group, price):
        self.name = name
        self.age_group = age_group
        self.price = price

    def display(self):
        print("Toy Name:", self.name)
        print("Age Group:", self.age_group)
        print("Price: Rs.", self.price)
        print("----------------------")


class Store:
    def __init__(self):
        self.toys = []

    def add_toy(self, name, age_group, price):
        toy = Toy(name, age_group, price)
        self.toys.append(toy)

    def display_toys(self):
        if len(self.toys) == 0:
            print("No toys available.")
        else:
            print("\nToy Store Inventory")
            for toy in self.toys:
                toy.display()


store = Store()

n = int(input("Enter number of toys: "))

for i in range(n):
    print("\nEnter details of toy", i + 1)
    name = input("Enter toy name: ")
    age_group = input("Enter age group: ")
    price = float(input("Enter price: "))

    store.add_toy(name, age_group, price)

store.display_toys()