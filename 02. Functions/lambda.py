def get_salary(employee):
    return employee["salary"]

employees = [
    {"name":"Alice", "salary": 50000},

    {"name":"Bob", "salary": 12300},
    {"name":"Charlie", "salary": 40000}
]
sorted_employees =sorted(employees, key=get_salary)
print(sorted_employees)