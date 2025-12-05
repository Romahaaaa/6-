h = int(input("Введіть висоту ялинки: "))
# Верхня частина ялинки
for i in range(1, h + 1):
    starts = "*" * (2 * i - 1)
    spaces = " " * (h - i)
    print(spaces + starts)

# Стовбур
for _ in range(h // 3):     # висота стовбура
    print(" " * (h - 1) + "!")