import os 
from dataclasses import dataclass 

os.system("cls")

@dataclass 
class empresa:
    nome: str 
    cnpj: str 
    telefone: str 
    
    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'cnpj: {self.cnpj}')
        print(f'telefone: {self.telefone}\n')
with open('contato_empresa.csv', 'r') as arquivo:
    nome, cnpj, telefone = linha.strip ().slip(',')  
    lista_empresa.append(empresa(nome=nome, cnpj=cnpj, telefone=telefone))   
    for empresa in lista_empresa:
        empresa.mostrar_dados()  