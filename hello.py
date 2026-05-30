name = "Python Learner"
print (f"Hello, {name}!")

numbers = [1,2,3,4,5]
print(f"numbers: {numbers}")

total = sum(numbers)
print(f"total: {total}")


message = "Hello"

print (message + "world!")

message = message.upper()
print(message)


print(type(42.4))

result = 10 / 3

print(result)

sai = 2 + 3


area = 6 * 4

result = 10//3

result = 10//2

million = 1_00_000


paragraph = """"this is 
a multi line 
String """

stars = "*" * 5

message = "Hello"
print(len(message))






age = 18
vote = age >= 19 


age = 25

print(age>=25)
print (age==25)



name =  "Hey this is Jay"

name.lower()
name.title()


name =  "vinay"
print(name)
star = "-" * 10



messy = "Hello  world  "

print(messy.strip())


temprature = 31
if temprature > 30:
    print("It's very Hot!!!!!!")
elif temprature > 25:
    print("It's hot!") 
else:
    print("It's nice weather!")

score = 56

if score > 90:
    print("A - Excellent!")
elif score > 80:
    print("B - Good Job!")
elif score > 70:
    print("C - Keep it up!")
else:
    print("F - Need to Improve!")



has_ticket = False
age = 18

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!!!")
    else:
        print("Need Supervision")
else:
    print("Buy a Ticket!!!")


for i in range(5):
    print(i)

for i in range(0,6, 2):
    print(i)


count = 0
while count < 5:
    print(f"count is {count}")
    count = count + 1


my_list = []

mixed = ["hello", 42, True, 3.24]
mixed[3]

mixed[0:3]
mixed[0] = "sai"
mixed[0:5]
mixed.append("apple")
mixed.remove("apple")
mixed[-1]
last = mixed.pop()



person = {
    "name" : "Alice",
    "age" : 29,
    "job" : "No"
}

person["name"] = "John"
person["Email"] = "abc@gmail.com"
del person["age"]

person.keys()





def greeting():
    print("Hello World!!!")

greeting()

def weather_check():
    temprature = 30
    if temprature > 25:
        print("Its hot!")
    else:
        print("It's a nice weather")

weather_check()
weather_check()



def names(first_name = "Dave", last_name = "Sai"):
    print(f"Hello my name is, {first_name} {last_name} ")

names(first_name = "PK")


import math

result = math.sqrt(16)

print(result)

from math import sqrt, pi

sqrt(16)

import random

result = random.randint(1,10)

import datetime

today = datetime.date.today()

datetime.time()

import pandas as p




import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data)

data.keys()


temp =data["current"]["temperature_2m"]


latitude = 48.25
longitude = 2.35

url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

response = requests.get(url)
data = response.json()

def get_weather(latitide, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    data = response.json()
    return data["current"]["temperature_2m"]                        

paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Paris: {paris_temp}°C")
print(f"London: {london_temp}°C")
print(f"Tokyo: {tokyo_temp}°C")