"""Проект FitLife - MVP версия 1.0"""


# Функция "Приветствие"
def greeting():
    """Приветствие"""
    print('=' * 50)
    print("   WELCOME TO THE FITNESS BOT! LET'S GET STARTED   ")
    print('=' * 50)


# >>> СТАРТ ПРОГРАММЫ>>>
greeting()

# 1 Ввод имени / возраста
try:
    user_name = input("\nWhat is your name?\n")
    if len(user_name) < 2:
        raise ValueError

except ValueError:
    print("ERROR! Your name is to short! Try again")
    user_name = input("\nWhat is your name?\n")

print(f"Nice to meet you {user_name}!")

try:
    user_age = int(input("\nWhat is your age?\n"))

except ValueError:
    print("ERROR! Your answer must be contain only numbers! Try again")
    user_age = int(input("\nWhat is your age?\n"))

# 2 Ввод параметров веса/роста для рассчета
try:
    user_weight = float(input("\nEnter your weight in kilograms:\n"))
except ValueError:
    print("ERROR! Your answer must be contain only numbers! Try again.")
    user_weight = float(input("\nEnter your weight in kilograms:"))

user_weight = round(user_weight, 1)

try:
    user_height = float(input("\nPlease enter your height in meters\n"))
except ValueError:
    print("ERROR! Your answer must be contain only numbers! Try again.")
    user_height = float(input("\nEnter your height in meters:\n"))
user_height = round(user_height, 1)


# 3 Рассчет Индекса Массы Тела
def bmi_calculate(user_weight, user_height):
    """Рассчета Индекса Массы Тела (BMI) по формуле"""
    return round(user_weight / user_height ** 2, 1)


# 4 Рассчет нормы потребления воды
def water_calculate(user_weight):
    """Рассчет нормы потребления воды по формуле"""
    water_norm_ml = user_weight * 30
    water_lt = water_norm_ml / 1000
    return round(water_lt, 1)


print("\nWAIT! Now we are calculating your body mass index (BMI)...\n")

print('=' * 50)
print(f"\nDear {user_name}. Thanks for waiting! All READY!\n")

print(f"For your weight {user_weight} kg and height {user_height} m \n")

print("Your personal body mass index (BMI) is", end=" ")
bmi = bmi_calculate(user_weight, user_height)
print(f"{bmi}\n")

print("Also, we have calculated your recommended water consumption.\n")
print(f"According to your age {user_age}")
water = water_calculate(user_weight)
print(f"Your water norm is {water}", end=" ")
print("liters per day.\n")

print('=' * 50)
print("    THE CALCULATION IS COMPLETE! STAY HEALTHY!")
print('=' * 50)
