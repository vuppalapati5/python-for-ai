class OpenAIClient:
    def __init__(self, name, model):
        self.name = name
        self.model = model
    
    def show_info(self):
        print(self.name)
        print(self.model)
    
client1 = OpenAIClient("OpenAI", "GPT-4")

client1.show_info()



class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

sample = person("vinay",30)

sample.show_info()



class Car:
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color
    
    def show_cars(self):
        print(f"Brand: {self.brand}")
        print(f"Color: {self.color}")

obj = Car("Toyota", "Red")
obj2 = Car("Honda", "Blue")
obj.show_cars()



class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def show_results(self):
        print(f"Student: {self.name}")
        print(f"Marks: {self.marks}")

obj1 = Student("Vinay", 95)
obj2 = Student("Vinay", 95)

obj1.show_results()
obj2.show_results()


class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width
    def calculate_area(self):
        self.area = self.length * self.width
        print(f"Area: { self.area }")

obj1 = Rectangle(10,5)
obj1.calculate_area()


class BankAccount:
    def __init__(self, account_holder,balance):
        self.account_holder = account_holder
        self.balance = balance
    def show_balance(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Balance: {self.balance}")
obj1 = BankAccount("Vinay", 1000)
obj2 = BankAccount("Jhon", 2500)
obj1.show_balance()
obj2.show_balance()




class APIConfig:
    def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"

# Create different configurations
# Using positional for required arg, named for optional
dev_config = APIConfig("sk-dev-key", max_tokens=50)

# Using all named arguments (clearest)
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

# Access the configuration
print(dev_config.model)        # gpt-3.5-turbo
print(prod_config.model)       # gpt-4
print(prod_config.max_tokens)  # 1000