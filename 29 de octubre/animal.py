class Animal:
    def __init__(self,nombre,edad):
        self.nombre=nombre
        self.edad=edad

    def presentar(self):
        print(f"hola, soy {self.nombre} y tengo {self.edad} años")

class Perro(Animal):
    def __init__(self, nombre, edad):
        super().__init__(nombre, edad)

    def comer(self):
        print(f"{self.nombre} esta comiendo su comida favorita")

class Gato(Animal):
    def __init__(self, nombre, edad):
        super().__init__(nombre, edad)

    def caminar(self):
        print(f"{self.nombre} esta caminando silenciosamente")

perro=Perro("pancho",4)
gato=Gato("paco",3)

perro.presentar()
perro.comer()

gato.presentar()
gato.caminar()