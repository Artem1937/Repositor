print("=== АНКЕТА КОРИСТУВАЧА ===")

name = input("Ім'я: ")
surname = input("Прізвище: ")
age = input("Вік: ")
gender = input("Стать: ")

city = input("Місто проживання: ")
school = input("Навчальний заклад: ")
class_group = input("Клас / група: ")

favorite_subject = input("Улюблений предмет: ")
hobby = input("Хобі: ")
sport = input("Спорт: ")

dream = input("Мрія: ")
profession = input("Майбутня професія: ")

print("\n=== РЕЗУЛЬТАТ ===")
print(f"ПІБ: {surname} {name}")
print(f"Вік: {age}")
print(f"Стать: {gender}")
print(f"Місто: {city}")
print(f"Навчальний заклад: {school}")
print(f"Клас / група: {class_group}")
print(f"Улюблений предмет: {favorite_subject}")
print(f"Хобі: {hobby}")
print(f"Спорт: {sport}")
print(f"Мрія: {dream}")
print(f"Професія: {profession}")

