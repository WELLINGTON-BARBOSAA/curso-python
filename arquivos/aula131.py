# @property - um getter no modo Pythônico
# getter - um método para obter um atributo
# cor -> get_cor()
# modo pythônico - modo do Python de fazer coisas
# @property é uma propriedade do objeto, ela
# é um método que se comporta como um
# atributo 🤯 🤯 🤯
# Geralmente é usada nas seguintes situações:
# - como getter
# - p/ evitar quebrar código cliente
# - p/ habilitar setter
# - p/ executar ações ao obter um atributo
# Código cliente - é o código que usa seu código

# get real da programação -  pegar/consultar valor



'''Quero deixar uma pergunta para você pensar:
Se temos um Getter tradicional e podemos substituí-lo 
por @property, qual seria a vantagem de utilizar @property 
em um projeto que já possui várias classes e métodos sendo utilizados?
Essa pergunta ajuda a entender justamente o problema de 
quebrar o código cliente que você comentou anteriormente.'''


"""Getter serve para poder de uma forma indireta puxar o atributo da classe principal
para sua subclasse, para dentro dela poder editar sem mexer na principal"""


class Wellington:
    def __init__(self, nome, sobrenome):
        self._nome = nome
        self._sobrenome = sobrenome

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        print('PRINT DO SETTER')
        self._nome = valor

    @property
    def sobrenome(self):
        return self._sobrenome

    @sobrenome.setter
    def sobrenome (self, sevalor):
        print('Print do SEGUNDO SETTER')
        self._sobrenome = sevalor


pri_nome = Wellington('Gomes', 'Barbosa')
pri_nome.nome = 'Sousa'
pri_nome._sobrenome = 'Alves'
print(pri_nome.nome)
print(pri_nome.sobrenome)
