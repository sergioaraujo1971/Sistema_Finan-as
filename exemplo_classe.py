#desenho de uma classe em python da forma mais simples :
class Cliente:
    def __init__(self, nome, email):

        self.nome = nome
        self.email = email

    def exibirNome_Email(self):
        print(self.nome, self.email)

    def exibirMensagem(self):
        print("Esse é o cliente")

sergio = Cliente("sergio","sergioaraujo@gmail.com")
sergio.exibirMensagem()
sergio.exibirNome_Email()
