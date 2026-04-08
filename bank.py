print("Bem vindo ao TrabyBank")
print("-----------------------")

users = [
     {"name": "Riquelmy", "cpf": "33377733370"},

]

def newUser(users):
    print()
    print("CADASTRO DE NOVO USUARIO")


    name = input("Digite seu nome completo: ")
    first_name = name.split()[0]
    cpf = input(f"Muito bem {first_name}, agora precisamos que você nos forneça seu CPF: ")

    user = {
         "name": name,
         "cpf": cpf
    }

    users.append(user)

def findUser(users, cpf):
    for user in users:
        if user["cpf"] == cpf:
            return user
    return None

def showUsers():
    print("Consultar clientes em nosso banco de dados")
    cpf = input("Insira o CPF deseja verificar: ")
    user = findUser(users, cpf)

    if user:
          print(f"O usuario: {user['name']} está em nosso banco de dados")
    else:
        print("Cliente não encontrado")

while True:
    print("1. CADASTRO DE NOVO USUARIO")
    print("2. Buscar lista de clientes ativos")

    option = input("Escolha sua opção: ")


    match option:
            case "1":
                newUser(users)

            case "2":
              showUsers()

            case "3":
              print("Encerrando sistema...")
              break
              
            case _:
                print("Opção invalida")