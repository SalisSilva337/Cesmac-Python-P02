import login

email = input("digite um email ")
senha = input("digite uma senha ")

if login.autenticar(email, senha) == True:
    print("bem vindo adm!") 
else:
    print("vc não é o adm")

