# Smartphone class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... ")

    def info(self):
        print(f"Smartphone: {self.brand} {self.model}, Storage: {self.storage}GB")


# Child class inheriting from Smartphone
class SmartPhoneWithCamera(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"{self.brand} {self.model} took a {self.camera_megapixels}MP photo ")


# Example usage
phone1 = Smartphone("Samsung", "Galaxy S22", 256)
phone1.info()
phone1.call("0712345678")

phone2 = SmartPhoneWithCamera("Apple", "iPhone 14", 512, 48)
phone2.info()
phone2.take_photo()
