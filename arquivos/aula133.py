# Encapsulamento (modificadores de acesso: public, protected, private)
# Python NÃO TEM modificadores de acesso
# Mas podemos seguir as seguintes convenções
#   (sem underline) = public
#       pode ser usado em qualquer lugar
# _ (um underline) = protected
#       não DEVE ser usado fora da classe
#       ou suas subclasses.
# __ (dois underlines) = private
#       "name mangling" (desfiguração de nomes) em Python
#       _NomeClasse__nome_attr_ou_method
#       só DEVE ser usado na classe em que foi
#       declarado.


class Modificadores:
    def __init__(self):
        self.public = 'ISTO É PÚBLICO'
        self._protected = 'ISTO É PROTEGIDO - SÓ A CLASSE E SUBCLASSE PODEM ACESSAR'
        self.__private = 'ISTO É PRIVADO - SOMENTE A CLASSE PRINCIPAL PODE MEXER'

    def metodo_publico (self):
        print('PERTENCE AO PUBLICO')
        return 'Pertence ao Publico'

    def metodo_protected(self):
        print('PERTENCE AO')
        return 'METODO PROTEGIDO'

    def metodo_private (self):
        print('ISTO NEM ERA PARA ACONTECER KKKKK')
        return 'ISTO NEM ERA PARA ACONTECER KKKKK'
    
f = Modificadores()
# print(f.metodo_publico()) 
# print(f._protected)
# print(f.metodo_protected())
# print(f.__private)
# print(f.metodo_private())
print(f.__dict__)