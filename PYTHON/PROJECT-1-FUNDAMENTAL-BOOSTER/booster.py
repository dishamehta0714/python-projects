import datetime


print("welcome to the interactive personal data collector!")


name=input("enter your name:\n")

birth_date=int(input("enter your birth date:\n"))

age=int(input("enter your age:\n"))

father_name=input("enter your father name:\n")

height=float(input("enter your height in meters:\n"))

mobile_number =int(input("enter your mobile number:\n"))

education=input("enter your education:\n")

house_number=int(input("enter your house number:\n"))

town_name=input("enter your town or area name:\n")

city_name=input("enter your city  name:\n")

postel_pin=int(input("enter your postel code:\n"))


print("thank you! here is the information we collected:\n")


print(f"Name:{name},(Type:{type(name)},Memory Address:{id(name)})")

print(f"Birth Date:{birth_date},(Type:{type(birth_date)},Memory Address:{id(birth_date)})")

print(f"Age:{age},(Type:{type(age)},Memory Address:{id(age)})")

print(f"Father_Name:{father_name},(Type:{type(father_name)},Memory Address:{id(father_name)})")

print(f"Height:{height},(Type:{type(height)},Memory Address:{id(height)})")

print(f"Mobile_Number:{mobile_number},(Type:{type(mobile_number)},Memory Address:{id(mobile_number)})")

print(f"Education:{education},(Type:{type(education)},Memory Address:{id(education)})")

print(f"House_Number:{house_number},(Type:{type(house_number)},Memory Address:{id(house_number)})")

print(f"Town_Name:{town_name},(Type:{type(town_name)},Memory Address:{id(town_name)})")

print(f"City_Name:{city_name},(Type:{type(city_name)},Memory Address:{id(city_name)})")

print(f"Postel_Pin:{postel_pin},(Type:{type(postel_pin)},Memory Address:{id(postel_pin)})")


currentYear=datetime.datetime.now().year


userAge=currentYear - age

print(f"your birth year is approxmitely:{userAge },(based on your age of{age})")


print(f"thank you using The Personal Data Collector. Bye!!")