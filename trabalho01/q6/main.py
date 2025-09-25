import conversor_moedas as cvrm

# Q6 - Conversor de Moedas
# Crie a função que converte reais para dólares e dólares para reais (arquivo conversor.py)
# real_para_dolar e dolar_para_real. Caso o usuário não passe o tipo (real_para_dolar ou dolar_para_real) o default deve ser real_para_dolar <- padrão

opc = int(input("Qual operacao deseja realizar: \n 1-real para dolar \n 2-dolar para real \n"))
valor = float(input("Digite o valor: "))
cotacao = float(input("Digite a cotação do dólar: "))



if opc == 1: 
    print(f"\n{valor:.2f} reais equivalem a {cvrm.real_para_dolar(valor,cotacao):.2f} dólares.")
elif opc == 2:
    print(f"{valor:.2f} dólares equivalem a {cvrm.dolar_para_real(valor,cotacao):.2f} reais.")
else:
    print(f"\n{valor:.2f} reais equivalem a {cvrm.real_para_dolar(valor,cotacao):.2f} dólares.")