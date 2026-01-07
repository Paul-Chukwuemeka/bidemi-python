import math
import random
import datetime
import os
import requests

import util
# print("hello world")
# print(21 // 2)
# print(2+2)
# print(2-2)
# print(5/2)
# print(2%20)
# hello world

# int 
# string
# boolean
# float

# def greet():
#     user = input("what is your name? ")
#     email = input("What is your email address? ")
#     nickname = input("What is your nickname? ")
#     print(f"hello  {user}  {email}  {nickname}")
    
# greet()
# num = str(20)
# print(num)

# print(num * 3)

# age = int(input("input your age \n"))


# if age > 17:
#     print("You are of age!")
#     print("Here's a copy of GTA6 for you.")
#     if age > 50:
#         print("go home old person")
# elif age < 10:
#     print("go home to mummy")
# else:
#     print("You are not of age!")
#     print("no copy of GTA6 for you.")


# def test(a,b = 5):
#     calc = a * b
#     print(calc)

# test(5, 3)
 
 
# num = 0

# while num < 100:
#     if num % 15 == 0 and num != 0:
#         print("fizzbuzz")
#     elif num % 3 == 0 and num != 0:
#         print("fizz")
#     elif num % 5 == 0 and num != 0:
#         print("buzz")
#     else:
#         print(num)
#     num += 1



myList = [2,3,4,0,5,6,5, 10, 3, 9, 10,67,82,76,7,8]
# myList[5] = "odogwu"

# myList.append("560982")

# myList.insert(3,"inserted")

popped = myList.pop(1)

myList.remove(5)
myList.sort()

# print(max(myList))
# print(min(myList))
# print(sum(myList))

# print(myList)


# def getMax(l):
#     return max(l)



# max = getMax([2,98,0,76,78,43,2,567,86,87])

# print(max)


# for item in myList:
#     print(item)


# for count in range(100, 5,-5):
#     print("*"*count + f'{count}')
    
    
# matrix = [[1,2,3],[4,5,6],[7,8,9]]

# print(matrix[0][0])


# print(math.isnan(20))

myList = [2,3,4,5,87,6]
myTuple = (2,3,4,5,87,6)


# myList[3] = 10
# myTuple[5] = 50


# print(myTuple,myList)


# print(random.random(),random.random(),random.random(),random.random())


# print(datetime.)

# print(os.path)

# util.addition(2,5)

# def main():
#     try:
#         res = requests.get("https://dummyjson.com/products")
#         print(res.json())
#     except Exception as e:
#         print("request failed:", e)
    
# main()



# class enemy:
#     def __init__(self):
#         self.health = 100
#         self.dmg = 10
#         self.speed = 5
        
#     def data(self): 
#         return f"damage {self.dmg},health {self.health},speed {self.speed}"
    
#     def attack(self):
#         self.speed = 8
#         return f"enemy has attacked. Enemy data : damage {self.dmg},health {self.health},speed {self.speed}"
        

# enemy1 = enemy()

# print(enemy1.data())
# print(enemy1.attack())

# class User:
#     def __init__(self,name,email,password):
#         self.__name = name  #private
#         self.__email = email
#         self.__password = password
        
#     def getUser(self):
#         return f"{self.__email},{self.__name},{self.__password}"
#     def setname(self,name):
#         if len(name) > 0 :
#             self.__name = name
#             return f'name has been updated to {name}'
#         else:
#             "failed to update name: add input"
#     def setEmail(self,email):
#         if len(email) > 0 and "@" in email and "." in email :
#             self.__email = email
#             return f'email has been updated to {email}'
#         else:
#             "failed to update email: invalid email"

# user1 = User("Timi","qtyui@wudm.dj","qwertyu9876543")

# user1.__email = "Troll"
# print(user1.getUser())


# print(user1.setname("Mr Emmanuel"))



class Pet:
    def __init__(self,name,animal):
        self.__name = name
        self.__animal = animal
    
    @property
    def name(self):
        return f"Name: {self.__name}" 
    
    @property
    def type(self):
        return f"Type: {self.__animal}"
    
    @name.setter
    def name(self,name):
        if len(name) > 0:
            self.__name = name
            return name
        else:
            return "Invalid name"
    
    @type.setter
    def type(self,type):
        if len(type) > 0:
            self.__animal = type
            
newPet = Pet("Buski","dog")

newPet.name = "Ekute"

print(newPet.name)