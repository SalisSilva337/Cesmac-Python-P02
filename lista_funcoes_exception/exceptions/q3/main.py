try:
    num1 = float(input("digite um num: "))
    num2 = float(input("digite outro num: "))
    print(num1/num2)
except ZeroDivisionError:
    print("divisao por zero é inválida")
except ValueError:
    print("valor inválido, insira um numero")