import os 
from dataclasses import dataclass

os.system("cls")

@dataclass  
class Cliente: 
    nome: str
    email: int
    telefone: int 
    def mostrar_dados (self):
        print(f"nome: {self.nome}")
        print (f"email: {self.email}")
        print (f"telefone: {self.telefone}")

        lista_clientes[]
        
print("Solicitando dados ")
for i in range(2):
cliente = Cliente(
    nome=input("Digite seu nome: "),
    email=input("Digite seu peso: "),
    telefone=input("Digite sua altura:")
)    
lista_clientes.append(novo_cliente)
print("\nExibindo dados")
for cliente in lista_clientes:
print(f"nome: {cliente.nome}")
print(f"email: {cliente.peso}")
print(f"telefone: {cliente.altura}")
