class Gato:
    def __init__(self,nombre,edad):
        self.nombre=nombre
        self.edad=edad

    def comer(self):
     print(F"{self.nombre} esta cominedo su pescado favorito")

    def maullar(self):
      print(f"{self.nombre} dice: miau, miau")

    def saltar(self):
     print(f"a {self.nombre} le encanta saltar")


if __name__ == "__main__":
    mi_gato = Gato("alan", 4)  
    mi_gato.saltar()
    mi_gato.comer()
    mi_gato.maullar()   