cost = float(input())
tip_percent = float(input())
tip_amount = cost * (tip_percent / 100)
Meal = cost * (tip_percent / 100) + cost
print("Tip amount:", tip_amount)
print(Meal)
#42.75 tip 18%