import calculadora as calc


try:
    num1 = float(input("digite um num: "))
    num2 = float(input("digite outro num: "))
    calc.dividir(num1,num2)
except ZeroDivisionError:
    print("divisao por zero é inválida")
except ValueError:
    print("valor inválido, insira um numero")