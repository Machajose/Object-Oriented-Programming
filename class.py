#Parent class

class Device:
    def __init__(self, brand):
        self.brand = brand
    def power_on(self):
        return f"{self.brand} device is now ON."
    def power_off(self):
        return f"{self.brand} device is now OFF."

#Child class inheriting from Device
class Smartphone(Device):
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model 
        self.storage = storage
    def make_call(self, number):
        return f"Calling {number} from {self.model}."
    #LET US CREATE EVEN MORE FUNCTIONS FROM THE SMARTPHONE CLASS
    def take_photo(self):
        return(f"{self.model} is taking a photo.")
    def install_app(self, app_name):
     self.app_name = app_name
     return(f"{self.model} is installing {self.app_name} ")
    

   #Create OBJECTS 
phone = Smartphone("Apple", "iPhone 13", "128GB")
phone2 = Smartphone("Itel", "S15", "64GB")

#USE METHODS
print(phone.power_on())  # Inherited method
print(phone.make_call("01146557500"))  # Child class method

#CREATE OBJECTS FOR THE DEVICE CLASS
Laptop = Device("Dell")

#USE METHODS FOR THE DEVICE CLASS
print(Laptop.power_on())
print(Laptop.power_off())

#CREATE OTHER OBJECTS FOR THE SMARTPHONE CLASS
phone = Smartphone("Smasung", "Galaxy S21", "256GB")
PHONE = Smartphone("Tecno", "Camon 19", "128GB")

#USE METHODS FOR THE SMARTPHONE CLASS
print(phone.power_on())
print(phone.make_call("0987654321"))
print(PHONE.power_off())



#USE NEW FUNCTIONS
#CREATE OBJECTS
phone3 = Smartphone("Google", "Pixel 6", "128GB")

#USE METHODS
print(phone3.take_photo())
print(phone3.install_app("WhatsApp"))
print(PHONE.install_app("Truth_Serum"))
        
        


   