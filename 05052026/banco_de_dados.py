import os 

from dataclasses import dataclass

os.system("cls")

@dataclass
class Funcionario:
    nome: str
    idade: int
    
    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Idade: {self.idade}\n')
    
QUANTIDADE_FUNCIONARIOS = 2
lista_funcionarios = []

print('=Solicitando dados=')
for i in range(QUANTIDADE_FUNCIONARIOS):
    novo_funcionario = Funcionario(
        nome=input('digite seu nome: '),
        idade=input('Digite sua idade: ')
    )
print('')
lista_funcionarios.append(novo_funcionario)

print('exibindo dados') 
for funcionario in lista_funcionarios:
    Funcionario.mostrar_dados()
print('salvando dados')
with open ('lista_funcionarios.csv', 'a', encoding='utf-8') as arquivo:
    for funcionario in lista_funcionarios:
        arquivo.write(f'{funcionario.nome}, {funcionario.idade}\n')
        print('Salvo com sucesso!')
        
print('=Fim do programa=')