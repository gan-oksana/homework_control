import math


print("Our tasks:\n"
      "1 - formulas\n"
      "2 - credit\n"
      "3 - interstellar\n"
      "4 - speeding\n")


chosen_task = input("Choose task number: ")

if chosen_task == "1":
    a = float(input("Enter a number: "))
    b = float(input("Enter a number: "))
    x = float(input("Enter a number: "))
    s = math.pow(a,2)
    g = s + 4
    h = math.sqrt(g)
    l = math.pow(g,3)
    m = math.sqrt(l)
    print(math.trunc(s/3) + math.trunc(g/b) + math.trunc(h/4) + math.trunc(m/4))
    print(math.cos(x) + math.sin(x))
    k = x ** 2
    r = 2 * x - 1
    cube_root = math.cos(k) * math.cos(k) + math.sin(r) * math.sin(r)
    print(cube_root)
    p = math.pow(x, 2)
    d = math.sqrt(1 + math.sin(x) * math.sin(x))
    y = 5 * x + 3 * p * d
    print(y)

elif chosen_task == "2":

    amount = int(input("Сумма займа: "))
    pct = int(input("Годовая процентсная ставка: "))
    month = int(input("На сколько месяцев берете: "))
    pct = pct / 100
    month_pay = int((amount * pct * (1 + pct) ** month) / ((1 + pct) ** month - 1))
    print("Ваш месячный платеж составит: ", str(month_pay))
    summa = month_pay * month
    print("За весь период вы заплатите: ", str(summa))
    overpayment = month_pay * month - amount
    print("Сумма переплаты: ", str(overpayment))

elif chosen_task == "3":

    radius_one = int(input("Enter radius_one: mln km"))
    radius_two = int(input("Enter radius_two: mln km"))
    speed_one = int(input("Enter speed_one: km/h"))
    speed_two = int(input("Enter speed_two: km/h"))
    pi = 3.14
    l_one = 2 * radius_one * pi / speed_one
    l_two = 2 * radius_two * pi / speed_two
    print(l_one)
    print(l_two)
    if l_one > l_two:
        print("True")
    elif l_one < l_two:
        print("Falce")

elif chosen_task == "4":

    speed = float(input("Введите скорость (км/ч): "))
    zone = input("Выберите зону проезда (обычная зона/школьная зона): ")
    school_zone = zone.lower() == "школьная зона"

    if school_zone:
        norm = 20
        print("Высокий штраф")
    elif speed >= 40:
        print("Лишение прав")
    elif 20 <= speed < 40:
        print("Большой штраф")
    elif 0 < speed < 20:
        print("Предупреждение")
    else:
        print("Всё в порядке, скорость в пределах нормы")