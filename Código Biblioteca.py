with open("livros.txt","a") as arquivo:
    arquivo.write("")

def adicionar():
    
    titulo = input("Titulo: ")
    autor = input("Autor: ")
    with open("livros.txt","a") as arquivo:
        arquivo.write(f"{titulo}-{autor}\n")
    print("Livro adicionado!")
    
def listar():
    lista = {}
    
    with open("livros.txt","r") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            titulo, autor = linha.split("-")
            lista[titulo] = autor
    if len(lista) > 0:
        for livro in lista:
            print(f"{livro} - {lista[livro]}")
    else:
        print("Nenhum livro cadastrado.")
    
def buscar():
    
    lista = {}
    busca = input("Digite o Título: ")
    with open("livros.txt","r") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            titulo, autor = linha.split("-")
            lista[titulo] = autor
    if len(lista) > 0:
        if busca in lista:
            print(f"{busca} - {lista[busca]}")
        else:
            print("Nenhum livro encontrado.")
    else:
            print("Nenhum livro registrado.")
    
def remover():
    lista = {}
    busca = input("Digite o Título: ")
    with open("livros.txt","r") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            titulo, autor = linha.split("-")
            lista[titulo] = autor
    if len(lista) > 0:
        if busca in lista:
            print(f"{busca} - {lista[busca]} Removido!")
            del lista[busca]
            with open("livros.txt","w") as arquivo:
                for elemento in lista:
                    arquivo.write(f"{elemento}-{lista[elemento]}\n")
        else:
            print("Nenhum livro encontrado.")
    else:
            print("Nenhum livro registrado.")

def limpar():
    with open("livros.txt","w") as arquivo:
        arquivo.write("")
    print("Biblioteca Limpa!")
    
def menu():
    
    print("=== SISTEMA DE BIBLIOTECA ===")
    print("1 - Adicionar livro")
    print("2 - Listar livros")
    print("3 - Buscar livro")
    print("4 - Remover livro")
    print("5 - Limpar Biblioteca")
    print("6 - Sair")

def main():
    
    while True:
        menu()
        comando = input("Escolha uma opção: ")
        
        if comando == "1":
            adicionar()
        elif comando == "2":
            listar()
        elif comando == "3":
            buscar()
        elif comando == "4":
            remover()
        elif comando == "5":
            limpar()
        elif comando == "6":
            print("Você saiu do sistema!")
            break
        else:
            print("Comando inválido!")
        
    
main()