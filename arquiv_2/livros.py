import os
from dataclasses import dataclass

os.system('cls')

@dataclass
class livros:
    nome: str
    autor: str
    categoria: str
    preço: float
    def mostrar_livros (self):
        print(f'Nome: {self.nome}')
        print(f'autor: {self.autor}')
        print(f'categoria: {self.categoria}\n')
        print(f'preço: {self.preço}\n')
QUANTIDADE_LIVROS = 3
lista_livros = []

print('= Solicitnado dados =')
for i in range(QUANTIDADE_LIVROS):
    novos_livros = livros(
        nome=input('Digite o nome do livro que deseja: '),
        autor=input('Digite o nome do autor: '),
        categoria=input('Qual a categoria que deseja acessar: '),
        preço=float(input('Digite o preço do livro que deseja:'))
    )
    print('')
    lista_livros.append(novos_livros)

print('= Salvando dados =')
with open('contato_livros.csv', 'a', encoding='utf-8') as arquivo:
    for livro in lista_livros:
        arquivo.write(f'{livro.nome}, {livro.autor}, {livro.categoria}, {livro.preço}\n')
    print('Salvo com sucesso!')

print('= Consultando arquivos =')
lista_livros = []
with open('catalogo_livros.csv', 'a+', encoding='utf-8') as arquivo:
    for linha in arquivo:
        nome, autor, categoria, preço = linha.strip().split(', ')
        lista_livros.append(livros(
            nome=nome,
            autor=autor,
            categoria=categoria,
            preço=float(preço)
        ))
for livro in lista_livros:
    livro.mostrar_dados()
print('= Fim do programa. =')

print("Você deseja acessar o menu de livros (s/n)?")
if input().lower() == 's':
    print("menu")
    print("""
====SISTEMA DE CADASTRO===
""")
codigo = int(input("Digite o codigo do livro que deseja acessar: "))
match codigo:
        case 1:
            print("A revolução dos bichos / 10,00$")
        case 2:
            print("O pequeno principe / 50,00$")
        case 3:
            print("Boa noite pumpum / 70,00$")

print("==============VALEU=================")