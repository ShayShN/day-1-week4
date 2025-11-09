
# class Student:
    
#     def __init__(self, name):
#         self.__name = name
        
#     def get_name(self):
#         return self.__name
    
#     def set_name(self, new_name):
#         self.__name = new_name
        
# class Vehicle:
    
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
        
#     def start (self):
#         return f'{self.brand} {self.model} engine started!'
    
# class Car(Vehicle):
    
#     def __init__(self, brand, model, doors):
#         super().__init__(brand, model)
#         self.doors = doors
        
#     def start(self):
#         super().start()
#         print(f'the num of doors: {self.doors}, ' + super().start())
        
# car1 = Car("toyota", "camery", 5)
# car1.start()
    
    


# atbash = {"a": "z",
#           "b": "y",
#           "c": "x",
#           "d": "w",
#           "e": "v",
#           "f": "u",
#           "g": "t",
#           "h": "s",
#           "i": "r",
#           "j": "q", 
#           "k": "p",
#           "l": "o",
#           "m": "n"}



#בלי ASCII

# atbash = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]

# def user_ask():
#         user_input = input("enter a letter: ")
#         user_str = ""
#         for i in user_input:
            
#             if i.isalpha():
#                 user_str += i.lower()
#             else:
#                 user_str += i
#         return user_str
    
# def encode(massag):
#     mass = ""
#     for i in massag:
#         if i in atbash:
#             index = atbash.index(i)
#             mass += atbash[::-1][index]
#         else:
#             mass += i
#     return mass
  

# user_s = user_ask()              
# encplos = encode(user_s)  
# print(encplos)
# file_code = "secret.txt"
# with open(file_code, "w") as f:
#     f.write(encplos)

 
 
 
# #עם ASCII

# #1
# def user_ask():
#     return input("enter a sentence: ")

# def encode(sentence: str):
#     arr = " "
#     for i in sentence:
#         if i.isupper():
#             u = ord(i) - 65
#             arr += chr(90 - u)
#         elif i.islower():
#             l = ord(i) - 97
#             arr += chr(122 - l)
#         else:
#             arr += i
#     return arr        

# Encapsulation = encode(user_ask())

# file_code = "secret.txt"
# with open(file_code, "w") as f:
#     f.write(Encapsulation)            
            
# def show_secret(file_name):
#     with open(file_name, "r") as b:   
#         print(f' the original sentence: {encode(b.read())}')      
 
# show_secret("secret.txt")                
              
                

#2

with open("mixed_stories.txt", "r") as f:
    for index, line in enumerate(f, 1):
        print(index, line)
        if index % 2 == 0:
            a = open("story_A.txt", "a")
            a.write(line) 
        elif index % 2 != 0:
            b = open("story_B.txt", "a") 
            b.write(line)  
    a.close()
    b.close()




















