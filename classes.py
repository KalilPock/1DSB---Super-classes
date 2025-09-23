class Personagem:
    def __init__(self, nome, nivel_de_vida, forca):
        self.nome = nome
        self.nivel_de_vida = nivel_de_vida
        self.forca = forca

    def atacar(self):
        print(f"{self.nome} ataca com {self.forca} de força.")

    def exibir_status(self):
        print(f"Nome: {self.nome}")
        print(f"Vida: {self.nivel_de_vida}")
        print(f"Força: {self.forca}")

class Guerreiro(Personagem):
    def __init__(self, nome, nivel_de_vida, forca, tipo_de_arma):
        super().__init__(nome, nivel_de_vida, forca) # Chama o construtor da classe Personagem
        self.tipo_de_arma = tipo_de_arma

    # Adiciona um novo método específico de Guerreiro
    def usar_escudo(self):
        print(f"{self.nome} levanta o escudo para se defender!")

# Criando uma instância da classe Guerreiro
guerreiro = Guerreiro("Conan", 150, 25, "Espada")

# Criando uma instância da classe Mago
mago = Mago("Merlin", 80, 10, 50)

# Usando métodos herdados da classe Personagem
print("--- Status do Guerreiro ---")
guerreiro.exibir_status()
guerreiro.atacar()

print("\n--- Status do Mago ---")
mago.exibir_status()
mago.atacar()

# Usando métodos específicos de cada subclasse
guerreiro.usar_escudo()
mago.lancar_magia()
