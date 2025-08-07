import pulp

# Створюємо модель максимізації
model = pulp.LpProblem("Maximize_Total_Production", pulp.LpMaximize)

# Змінні: x — лимонад, y — фруктовий сік
x = pulp.LpVariable('Lemonade', lowBound=0, cat='Integer')
y = pulp.LpVariable('Fruit_Juice', lowBound=0, cat='Integer')

# Цільова функція: максимізувати сумарну кількість напоїв
model += x + y, "Total_Production"

# Обмеження
model += 2 * x + y <= 100, "Water_Limit"
model += x <= 50, "Sugar_Limit"
model += x <= 30, "Lemon_Juice_Limit"
model += y <= 20, "Fruit_Puree_Limit"

# Розв'язання моделі
model.solve()

# Вивід результатів
print(f"Статус: {pulp.LpStatus[model.status]}")
print(f"Кількість лимонаду: {x.varValue}")
print(f"Кількість фруктового соку: {y.varValue}")
print(f"Загальна кількість: {pulp.value(model.objective)}")
