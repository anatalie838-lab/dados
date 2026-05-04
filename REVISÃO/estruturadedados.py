import os 
from dataclasses import dataclass

os.system("cls")

@dataclass  
class Cliente: 
    nome: str
    idade: int 
    peso: int
    altura: int 
    def mostrar_dados (self):
        print(f"nome: {self.nome}")
        pirnt(f"idade: {self.idade}")

        lista_clientes[]
        
print("Solicitando dados ")
for i in range(2):
cliente = Cliente(
    nome=input("Digite seu nome: "),
    idade=input("Digite sua idade: "),
    peso=input("Digite seu peso: "),
    altura=input("Digite sua altura:")
)    
lista_clientes.append(novo_cliente)
print("\nExibindo dados")
for cliente in lista_clientes:
print(f"nome: {cliente.nome}")
print(f"idade: {cliente.idade}")
print(f"peso: {cliente.peso}")
print(f"altura: {cliente.altura}")