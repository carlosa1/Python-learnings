# 1. მოცემულია ტექსტი:
# sentence = "Python is an interesting programming language"

# შეასრულეთ შემდეგი მოქმედებები:
# 1. დაბეჭდეთ სტრინგის სრული სიგრძე.
# 2. დაბეჭდეთ პირველი 10 სიმბოლო.
# 3. დაბეჭდეთ ბოლო 10 სიმბოლო.
# 4. შეცვალეთ interesting სიტყვით powerful.
# 5. დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
# 6. დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.

# sentence = "Python is an interesting programming language"
# # 1
# print(len(sentence))
# # 2
# print(sentence[:10])
# # 3
# print(sentence[-10:])
# # 4
# sentence = sentence.replace("interesting", "powerful")
# print(sentence)
# # 5
# print(sentence.upper())
# # 6
# print(sentence.lower())


# # 2. შექმენით შემდეგი ცვლადები(შემოაყვანინეთ მომხმარებელს):
# # - name
# # - surname
# # - age
# # - city
# # - favorite_language
# # - hobby

# # თქვენი ცვლადების გამოყენებით დაბეჭდეთ ქვემოთ მოცემული ფორმატის მსგავსი ტექსტი:
# # ========== MY PROFILE ==========

# # Name: Giorgi Beridze
# # Age: 22
# # City: Tbilisi
# # Favorite programming language: Python
# # Hobby: Reading books

# # ================================


# # name = input("Your name: ")
# # surname = input("Your surname: ")
# # age = input("Your age: ")
# # city = input("Your city: ")
# # favorite_language = input("Your favorite programming language: ")
# # hobby = input("Your hobby: ")


# # print("========== MY PROFILE ==========")
# # print("Name:", name, surname)
# # print("Age:", age)
# # print("City:", city)
# # print("Favorite programming language:", favorite_language)
# # print("Hobby:", hobby)
# # print("================================")







# Task 4
# 1. დაწერეთ პროგრამა რომელიც მომხმარებელს ჰკითხავს წონას(კგ) და სიმაღლეს(მ), შეყვანილი მონაცემების 
# საფუძველზე გამოითვლის BMI-ს(Body Mass Index). ფორმულა: წონა გაყოფილი სიმაღლის კვადრატზე
# თუ BMI ნაკლებია 19-ზე, გამოიტანეთ ინფო რომ ის არის underweight
# თუ BMI არის 19 და 25 შორის, გამოიტანეთ ინფო რომ ის არის normalweight
# თუ BMI მეტია 25-ზე, გამოიტანეთ ინფო რომ ის არის overweight


weight = float(input("Enter your weight in kg "))
height = float(input("Enter your height in m "))
bmi = weight / (height ** 2)
print("Your BMI is:", bmi)  
if bmi < 19:
    print("You are underweight")
elif 19 <= bmi <= 25:
    print("You have a normal weight")
elif 25 < bmi <= 30:
    print("You're on the edge. time to start exercising and eating healthy")
else:
    print("You are overweight")

# 2. დაწერეთ კალკულატორის პროგრამა, რომელიც მომხმარებელს შეეკითხება ორ რიცხვს და არითმეტიკულ ოპერატორს,
# შესაბამისი ოპერატორის საფუძველზე გამოითვლის ამ ორი რიცხვის შედეგს.

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2

print("Result:", result)


# 3. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება 3 რიცხვს, ჯერ შეამოწმეთ ეს რიცხვები არ უდრიდეს ერთმანეთს,
# თუ რომელიმე ორი ერთმანეთს უდრის, დაპრინტეთ რომ შეიყვანოს განსხვავებული რიცხვები. თუ რიცხვები განსხვავებულია, 
# იპოვეთ ყველაზე დიდი რიცხვი. არ გამოიყენოთ max ფუნქცია!

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

if num1 == num2 or num1 == num3 or num2 == num3:
    print("Please enter different numbers.")
else:
    if num1 >= num2 and num1 >= num3:
        print("The largest number is:", num1)
    elif num2 >= num1 and num2 >= num3:
        print("The largest number is:", num2)
    else:
        print("The largest number is:", num3)       