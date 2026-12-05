# An e-commerce company organizes products using multiple levels. Create classes Product → ElectronicProduct → MobilePhone using multilevel inheritance and display product detailsclass Product:
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class ElectronicProduct(Product):
    def __init__(self, name, price, warranty_years):
        super().__init__(name, price)
        self.warranty_years = warranty_years


class MobilePhone(ElectronicProduct):
    def __init__(self, name, price, warranty_years, storage_gb):
        super().__init__(name, price, warranty_years)
        self.storage_gb = storage_gb

    def display_details(self):
        print(f"Product {self.name}")
        print(f"Price {self.price:,}")
        print(f"Warranty {self.warranty_years} year(s)")
        print(f"Storage {self.storage_gb} GB")


phone = MobilePhone("Nova X", 25000, 1, 128)
phone.display_details()
