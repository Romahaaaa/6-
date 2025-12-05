total = 0  #сума оцінок
for i in range(5):
    grade = float(input(f"Введіть оцінку N{i+1}: "))
    total += grade
    avarage = total / 5
    print("Середній бал:", avarage)