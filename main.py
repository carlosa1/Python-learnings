# 1. მოცემულია ტექსტი:
# sentence = "Python is an interesting programming language"

# შეასრულეთ შემდეგი მოქმედებები:
# 1. დაბეჭდეთ სტრინგის სრული სიგრძე.
# 2. დაბეჭდეთ პირველი 10 სიმბოლო.
# 3. დაბეჭდეთ ბოლო 10 სიმბოლო.
# 4. შეცვალეთ interesting სიტყვით powerful.
# 5. დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
# 6. დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.

sentence = "Python is an interesting programming language"
# 1
print(len(sentence))
# 2
print(sentence[:10])
# 3
print(sentence[-10:])
# 4
sentence = sentence.replace("interesting", "powerful")
print(sentence)
# 5
print(sentence.upper())
# 6
print(sentence.lower())


# 2. შექმენით შემდეგი ცვლადები(შემოაყვანინეთ მომხმარებელს):
# - name
# - surname
# - age
# - city
# - favorite_language
# - hobby

# თქვენი ცვლადების გამოყენებით დაბეჭდეთ ქვემოთ მოცემული ფორმატის მსგავსი ტექსტი:
# ========== MY PROFILE ==========

# Name: Giorgi Beridze
# Age: 22
# City: Tbilisi
# Favorite programming language: Python
# Hobby: Reading books

# ================================


name = input("Your name: ")
surname = input("Your surname: ")
age = input("Your age: ")
city = input("Your city: ")
favorite_language = input("Your favorite programming language: ")
hobby = input("Your hobby: ")


print("========== MY PROFILE ==========")
print("Name:", name, surname)
print("Age:", age)
print("City:", city)
print("Favorite programming language:", favorite_language)
print("Hobby:", hobby)
print("================================")
