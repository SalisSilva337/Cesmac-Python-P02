import qtd_palavras as qps

# Questão 1 - Manipulação de listas e strings

frase = input("Digite uma frase: ")
palavra = input("Digite uma palavra para buscar: ")

quantidade = qps.qtd_palavras_iguais(frase, palavra)

# Quantidade de Palavras
print(quantidade,"-", palavra)
