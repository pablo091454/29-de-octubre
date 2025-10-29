class Empleado:
   
    def __init__(self,nombre,salario):
        self.__nombre=nombre
        self.__salario=salario

  
    def presentacion(self):
        print(f"mi nombre es :{self.__nombre} y mi salario es {self.__salario}")
         

    def aumentar(self,aumento):
        self.__salario += self.__salario * (aumento/100)

    def mostrar_aumento(self):
        print(f"felicidades {self.__nombre} su salario a aumentado a  ${self.__salario}")
    

if __name__ == "__main__":
    empleado1 = Empleado("juan perez", 1000000)
    
    empleado1.presentacion()
    
    empleado1.aumentar(10)
    
    print("despues del aumento")
    empleado1.mostrar_aumento()


    


