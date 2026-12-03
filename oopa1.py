# # #object orineted approach,(classes, objects)

# """
# # class -> just a bluprint (variable/functions)-> (attribute/method)
# # object -> instance of the calss
# # """
# # class animal:
# #     a = 'lion' #variable   - > attribute

# #     def hello(): #user definer function    - > method
# #         print("this is hello function")

# # obj = animal()
# # obj1 = animal()

# # obj1.hello()
# # print(obj.a)




# class Vehicle:
#     def __init__(self,color,price,fuel_type):#Dunder methods
#         print("this is constructor")
#         self.color = color      #instance atrribute
#         self.price = price 
#         self.fuel_type = fuel_type
#      # this is known as declaration
#     def greet(self):         #instance method
#         print("this is greet")

#     @staticmethod          # this is a special function known as a decorator means the function below it doesnt need any object aka (self)
#     def show():        # neeche fwale func ko object ki koi need nhi hai run hone ke liye


# obj = Vehicle('kdj', "fdkjdf", "sdhldsh")#class initialize  #this is known as initialiation
# obj.show()






# class student:
#     school = 'dps'


    
#     @classmethod  #this method only works inside a class
#     def show(cls, new_school):
#         cls.school = new_school
#         print(cls.school)

# s1 = student()
# s2 = student()
# s1.show("kv")
# print(student.school)







#inheritance
#jab ek class dusri class ke sare attrivutes aur methods access kr paye
"""
1. single level -> ek parent class aur ek child class
2. multiple level --> 2 Parent aur 2 child class
3. hierarachial --> one parent class aur multiple class
4. multiple --> 
5. hybrid""" 



# #1.single level
# class vehicle:  #parent class / base class
#     def __init__(self, name):
#         self.name = name    # instance attribute 


#     def show(self):
#         print(f"this is vehicles class show method, vehicle is {self.name}")

# class electricCar(vehicle):  #child class / derived class
#     def __init__(self, name, battery):
#         super().__init__(name)
#         self.battery = battery 

#     def hello(self):
#         print(f"this is electric car class {self.name} , {self.battery}")

# obj = electricCar("maruti", "1200")
# obj.hello()



#2.multilevel 



class vehicle:
    def __init__(self, name):
        self.name = name
        
    def show(self, name):
        print(f"this is vehicle class {self.name}")


class electriccar(vehicle):
    def __init__(self, name, battery):
        super().__init__(name)
   
    def hello(self):
        print("this is electric car class")

class petrolcar(electriccar):
    def __init__(self, name, battery, mileage):
        super().__init__(name, battery)
        self.mileage = mileage

    def show2(self):
        print(self.name, self.battery, self.mileage)

obj = petrolcar("bmw, 1200, 23")
obj.show2()



# class Vehicle:
#     def __init__(self,color,price,fuel_type):#Dunder methods
#         print("this is constructor")
#         self.color = color      #instance atrribute
#         self.price = price 
#         self.fuel_type = fuel_type
#      # this is known as declaration
#     def greet(self):         #instance method
#         print("this is greet")

#     @staticmethod          # this is a special function known as a decorator means the function below it doesnt need any object aka (self)
#     def show():        # neeche fwale func ko object ki koi need nhi hai run hone ke liye


# obj = Vehicle('kdj', "fdkjdf", "sdhldsh")#class initialize  #this is known as initialiation
# obj.show()






# class student:
#     school = 'dps'


    
#     @classmethod  #this method only works inside a class
#     def show(cls, new_school):
#         cls.school = new_school
#         print(cls.school)

# s1 = student()
# s2 = student()
# s1.show("kv")
# print(student.school)







#inheritance
#jab ek class dusri class ke sare attrivutes aur methods access kr paye
"""
1. single level -> ek parent class aur ek child class
2. multiple level
3. hierarachial
4. multiple
5. hybrid"""



# #1.single level
# class vehicle:  #parent class / base class
#     def __init__(self, name):
#         self.name = name    # instance attribute 


#     def show(self):
#         print(f"this is vehicles class show method, vehicle is {self.name}")

# class electricCar(vehicle):  #child class / derived class
#     def __init__(self, name, battery):
#         super().__init__(name)
#         self.battery = battery 

#     def hello(self):
#         print(f"this is electric car class {self.name} , {self.battery}")

# obj = electricCar("maruti", "1200")
# obj.hello()



#2.multilevel 



class vehicle:
    def __init__(self, name):
        self.name = name
        
    def show(self, name):
        print(f"this is vehicle class {self.name}")


class electriccar(vehicle):
    def __init__(self, name, battery):
        super().__init__(name)
   
    def hello(self):
        print("this is electric car class")

class petrolcar(electriccar):
    def __init__(self, name, battery, mileage):
        super().__init__(name, battery)
        self.mileage = mileage

    def show2(self):
        print(self.name, self.battery, self.mileage)

obj = petrolcar("bmw, 1200, 23")
obj.show2()




# class Vehicle:
#     def __init__(self,color,price,fuel_type):#Dunder methods
#         print("this is constructor")
#         self.color = color      #instance atrribute
#         self.price = price 
#         self.fuel_type = fuel_type
#      # this is known as declaration
#     def greet(self):         #instance method
#         print("this is greet")

#     @staticmethod          # this is a special function known as a decorator means the function below it doesnt need any object aka (self)
#     def show():        # neeche fwale func ko object ki koi need nhi hai run hone ke liye


# obj = Vehicle('kdj', "fdkjdf", "sdhldsh")#class initialize  #this is known as initialiation
# obj.show()






# class student:
#     school = 'dps'


    
#     @classmethod  #this method only works inside a class
#     def show(cls, new_school):
#         cls.school = new_school
#         print(cls.school)

# s1 = student()
# s2 = student()
# s1.show("kv")
# print(student.school)







#inheritance
#jab ek class dusri class ke sare attrivutes aur methods access kr paye
"""
1. single level -> ek parent class aur ek child class
2. multiple level
3. hierarachial
4. multiple
5. hybrid"""



# #1.single level
# class vehicle:  #parent class / base class
#     def __init__(self, name):
#         self.name = name    # instance attribute 


#     def show(self):
#         print(f"this is vehicles class show method, vehicle is {self.name}")

# class electricCar(vehicle):  #child class / derived class
#     def __init__(self, name, battery):
#         super().__init__(name)
#         self.battery = battery 

#     def hello(self):
#         print(f"this is electric car class {self.name} , {self.battery}")

# obj = electricCar("maruti", "1200")
# obj.hello()



#2.multilevel 



# class vehicle:
#     def __init__(self, name):
#         self.name = name
        
#     def show(self, name):
#         print(f"this is vehicle class {self.name}")


# class electriccar(vehicle):
#     def __init__(self, name, battery):
#         super().__init__(name)
   
#     def hello(self):
#         print("this is electric car class")

# class petrolcar(electriccar):
#     def __init__(self, name, battery, mileage):
#         super().__init__(name, battery)
#         self.mileage = mileage

#     def show2(self):
#         print(self.name, self.battery, self.mileage)

# obj = petrolcar("bmw, 1200, 23")
# obj.show2() 

class A:
    def show_a(self):
        print("This is A class") 

class B:
    def show_b(self):
        print("This is B class") 

class C(A): #Hierarchical Inheritance 
    def show_c(self):
        print("This is C class") 

class D(B,C): #Multiple Inheritance
    pass 