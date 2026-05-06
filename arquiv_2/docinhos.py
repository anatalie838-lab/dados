import os 
from dataclasses import dataclass 
@dataclass 
class docinhos: 
    nome:str 
    sabor:str
    preço:float 
    def mostrar_docinhos(self):
        print(f'nome: {self.nome}')
        print(f'sabor: {self.sabor}')
        print(f'preço: {self.preço}\n')
QUANTIDADE_DOCINHOS = 5
Lista_docinhos = []
print('= Solicitando dados =')
for i in range(QUANTIDADE_DOCINHOS)
novos_docinhos = docinhos(
    nome=input('Digite o nome do docinho que deseja: '),
    sabor=input('Digite o sabor do docinho: '),
    preço=float(input('Digite o preço do docinho que deseja: '))
)
Lista_docinhos.append(novos_docinhos)
print('=salvando dados =')
with open('contato_docinhos.csv', 'a', encoding='utf-8') as arquivo:
    for docinho in Lista_docinhos:
        arquivo.write(f'{docinho.nome}, {docinho.sabor}, {docinho.preço}\n')
    print('Salvo com sucesso!')
    print ('= Consultando arquivos =')
    def ler_arquivo():
        try:
            print('\n- LISTA DE DOCINHOS NA LOJA -')
            lista_docinhos = []
            with open('cotalogo_docinhos.csv', 'r', encoding='utf-8') as arquivo:
                for linha in arquivo:
                    nome, sabor, preço = linha.strip().split(', ')
                    lista_docinhos.append(docinhos(nome, sabor, preço))
                    for docinho in lista_docinhos:
                        docinho.mostrar_docinhos()
                        print('-'*20)
                    except FileNotFoundError:
print('Arquivo não encontrado...')
while True:
    os.system('cls')
    print('''--- SISTEMA DE CADASTRO ---
    1 - Adicionar docinho
    2 - Listar docinhos
    3 - Sair      
         
          ''')
   
    opcao = int(input('Digite a opção desejada: '))

    match opcao:
        case 1:
            os.system('cls')
            print('- Cadastrar docinho -')
            novo_docinho = docinhos(
                nome= input('Nome: '),
                sabor= input('Sabor: '),
                preço= float(input('Preço: '))
            )
            Lista_docinhos.append(novo_docinho)
            with open('catalogo_docinhos.csv', 'a', encoding='utf-8') as arquivo:
                arquivo.write(f'{novo_docinho.nome}, {novo_docinho.sabor}, {novo_docinho.preço}\n')
            print('Docinho salvo com sucesso!')
        case 2:
            os.system('cls')
            ler_arquivo()
        case 3:
            print('Saindo do programa...')
            break