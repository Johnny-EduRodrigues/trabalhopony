from pony.orm import *

db = Database()
db.bind(provider='sqlite', filename = 'johnny.db', create_db=True)

class Pessoa(db.Entity):
    id = PrimaryKey(int, auto=True)
    nome = Required(str)
    email = Required(str)
    carros = Set('Carro')

class Carro(db.Entity):
    id = PrimaryKey(int, auto=True)
    placa = Required(str)
    modelo = Required(str)
    marca = Required(str)
    dono = Required(Pessoa)

def desenharMenu(opcoes, n):
    print("+","-"*n,"+")
    for p in opcoes:
        print("|", p.ljust(n), "|")
    print("+","-"*n,"+")

db.generate_mapping(create_tables=True)

opcoes = ["1 - Cadastrar carro", "2 - Cadastrar pessoa", "3 - Listar pessoas", "4 - Listar carros", "5 - Excluir carro", "6 - Excluir pessoas"]


with db_session:
    while True:
        desenharMenu(opcoes, 30)
        op = int(input("Escolha: "))

        if op == 1:
            placaset = input("Placa do carro: ")
            modeloset = input("Modelo do carro: ")
            marcaset = input("Marca do carro: ") 
            donoset = int(input("ID do dono: "))
            carroset = Carro(placa=placaset, modelo=modeloset, marca=marcaset, dono=donoset)
            commit()

        elif op == 2:
            nome = input("Nome: ")
            email = input("Email: ")
            pessoaset = Pessoa(nome=nome,email=email)
            commit()
        
        elif op == 3:
            pessoa = Pessoa.select()
            for p in pessoa:
                print("-"*20)
                print(f"{p.nome}, {p.carros.modelo}")
            
        elif op == 4:
            carro = Carro.select()
            for p in carro:
                print("-"*20)
                print(f"""
Placa: {p.placa}, Carro: {p.modelo}, Marca: {p.marca}, Dono: {p.dono.nome}
""")
        
        elif op == 5:
            cardel = int(input("ID do carro a ser deletado: "))
            if Carro.exists(id=cardel):
                Carro[cardel].delete()
                commit()
                print("Carro deletado com sucesso!")
            else:                print("Carro não encontrado.")

        elif op == 6:
            perdel = int(input("ID da pessoa a ser deletado: "))
            if Pessoa.exists(id=perdel,):
                Pessoa[perdel].delete()
                commit()
                print("Pessoa deletada com sucesso!")
            else:
                print("Pessoa não encontrada.")