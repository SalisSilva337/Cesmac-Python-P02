def calculo(peso, altura):
    imc = (peso/(altura**2))

    if imc < 18.5:
        print(f"abaixo do peso, seu imc: {imc}")
    elif imc >= 18.5 and imc <= 24.9:
        print(f"peso ideal, seu imc: {imc}")
    else:
        print(f"acima do peso, seu imc: {imc}")