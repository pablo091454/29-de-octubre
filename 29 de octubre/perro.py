class Perro:
    def __init__(self,nombre,edad):
        self.nombre=nombre
        self.edad=edad

    def comer(self):
     print(F"{self.nombre} esta cominedo su comida favorita")

    def ladrar(self):
      print(f"{self.nombre} dice: guau, guau")

    def presentarse(self):
     print(f"hola, soy {self.nombre} y tengo {self.edad} años")


if __name__ == "__main__":
    mi_perro = Perro("pancho", 4)  
    mi_perro.presentarse()
    mi_perro.comer()
    mi_perro.ladrar()   