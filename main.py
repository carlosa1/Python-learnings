# a = int(input("შეიყვანეთ a კათეტის სიგრძე: "))
# b = int(input("შეიყვანეთ b კათეტის სიგრძე: "))
# c = (a**2+b**2)**0.5
# s = (a*b)/2
# print("ჰიპოტენუზის სიგრძეა:", c)
# print("სამკუთხედის ფართობია", s)




seconds = int(input("შეიყვანეთ სასურველი წამი "))
hours=seconds//3600
minutes=(seconds%3600)//60
remaining_seconds=seconds%60

print("საათი:", hours)
print("წუთი:", minutes)
print("წამი:", remaining_seconds)
