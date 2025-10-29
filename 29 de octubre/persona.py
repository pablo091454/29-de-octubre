class Persona:
    def __init__(self,nombre,edad):
        self.nombre=nombre
        self.edad=edad

    def presentacion(self):
        print(f"Hola mucho gusto mi nombre es {self.nombre} y tengo {self.edad} años")
    
    def cumplir_años (self):
      cumple = self.edad + 1
      print(f" el otro año cumplo {cumple} años")

     
if __name__ == "__main__":
    persona_1= Persona("Pedro", 43)
    persona_1.presentacion()
    persona_1.cumplir_años()
