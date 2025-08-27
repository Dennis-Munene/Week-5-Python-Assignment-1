# Base Class
class Book:
    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self._pages = pages       # Protected attribute (Encapsulation)
        self.__price = price      # Private attribute (Encapsulation)

    # Method to display book info
    def display_info(self):
        return f"'{self.title}' by {self.author}, {self._pages} pages."

    # Getter for price (Encapsulation)
    def get_price(self):
        return self.__price

    # Setter for price
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Invalid price! Must be greater than 0.")

    # Method to read book
    def read(self):
        return f"Reading '{self.title}'..."

# Child Class (Inheritance)
class EBook(Book):
    def __init__(self, title, author, pages, price, file_size):
        super().__init__(title, author, pages, price)
        self.file_size = file_size  # in MB

    # Polymorphism: overriding read method
    def read(self):
        return f"Reading '{self.title}' on an e-reader. File size: {self.file_size}MB."

# Example usage
if __name__ == "__main__":
    # Create Book object
    book1 = Book("2023", " Nilabh Nishchhal", 256, 15.99)
    print(book1.display_info())
    print(book1.read())
    print("Price:", book1.get_price())

    # Modify price
    book1.set_price(12.99)
    print("Updated Price:", book1.get_price())

    # Create EBook object
    ebook1 = EBook("Python Made Easy", "Nilabh Nishchhal", 256, 9.99, 5)
    print(ebook1.display_info())
    print(ebook1.read())  # Notice polymorphism in action



    # Polymorphism
    # Base class
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement this method.")

# Subclasses with different move() behaviors
class Car(Vehicle):
    def move(self):
        print("Driving ")

class Plane(Vehicle):
    def move(self):
        print("Flying ")

class Boat(Vehicle):
    def move(self):
        print("Sailing ")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling ")

# Example usage
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat(), Bicycle()]

    for v in vehicles:
        v.move()   # Polymorphism: same method, different behavior

