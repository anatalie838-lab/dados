import os 

from dataclasses import dataclass

os.system("cls")

@dataclass
class cliente:
    nome: str
    idade: int
    telefone: int
    
def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Idade: {self.idade}\n')
        print(f'Telefone: {self.telefone}\n')
EMPRESA = 2
lista_empresa = []

print('=Solicitando dados=')
for i in range(EMPRESA):
    novo_cliente = cliente(
        nome=input('digite seu nome: '),
        idade=input('Digite sua idade: '),
        telefone=input('Digite seu telefone: ')
    )
print('')
lista_empresa.append(novo_cliente)

print('exibindo dados') 
for cliente in lista_empresa:
    cliente.mostrar_dados()
print('salvando dados')
with open ('contato_empresas.csv', 'a', encoding='utf-8') as arquivo:
    for cliente in lista_empresa:
        arquivo.write(f'{cliente.nome}, {cliente.idade}\n')
        print('Salvo com sucesso!')
        
print('=Fim do programa=')