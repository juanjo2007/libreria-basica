class Libros:
    def __init__(self, nombre_libro):
        self.nombre_libro = nombre_libro
        self.disponible = True

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"{self.nombre_libro} - {estado}"   
    
class SistemaLibreria:
    def __init__(self):
        self.libros = []

    def agregar_libro(self):
        print("Agregar libro")

        nombre_libro = input("Ingrese el nombre del libro: ")
        libro = Libros(nombre_libro)
        self.libros.append(libro)
        print("Libro agregado correctamente")

    def mostrar_libros(self):

        if len(self.libros) == 0:
            print("No hay libros agregados")

        for i, libro in enumerate(self.libros, 1):
            print(f"{i}. {libro}")    
        
    def prestar_libro(self):
        print("Prestación de libros")
        if len(self.libros) == 0:
            print("No hay libros para prestar")
            return

        for i, libro in enumerate(self.libros, 1):
            print(f"{i} - {libro}")

            prestar = int(input("¿Qué libro desea prestar?: "))

            if prestar < 1 or prestar > len(self.libros):
                print("Número invalido")
                return
            
        
            libro = self.libros[prestar - 1]

            if not libro.disponible:
                print("Este libro ya ha sido prestado")
                return
            
            libro.disponible = False
            print("El libro ha sido prestado correctamente")

    def devolver_libro(self):
        print("Devolución de libros")

        if len(self.libros) == 0:
            print("No hay libros para devolver")
            return
    
        
        for i, libro in enumerate(self.libros, 1):
            print(f"{i}. {libro}")
            devolver = int(input("¿Qué libro desea devolver?: "))

            if devolver < 1 or devolver > len(self.libros):
                print("Número invalido")
                return
            
        
            libro = self.libros[devolver - 1]

            if libro.disponible:
                print("Este libro está disponible, no hace falta devolverlo")
                return
            
            libro.disponible = True
            print("Libro devuelto correctamente")

    def eliminar_libro(self):
        print("Eliminar libro") 

        eliminar = int(input("¿Qué libro desea eliminar?: "))

        for i, libro in enumerate(self.libros, 1):
            if eliminar == i:
                self.libros.remove(libro)
                print("Libro eliminada correctamente")
                return
        print("Número inválido")
  
class Menu:
    def __init__(self):
        self.sistema = SistemaLibreria()

    def mostrar_menu(self):
        while True:
            print("Bienvenido a la biblioteca Ocampo")
            print("1. Agregar libro")    
            print("2. Ver libros")    
            print("3. Prestar libro")    
            print("4. Devolver libro")  
            print("5. Eliminar libro")  
            print("6. Salir") 

            op = input("Ingrese la opción que desee: ")

            if op == "1":
                self.sistema.agregar_libro()
            elif op == "2":
                self.sistema.mostrar_libros()
            elif op == "3":
                self.sistema.prestar_libro()
            elif op == "4":
                self.sistema.devolver_libro()
            elif op == "5":
                self.sistema.eliminar_libro()
            elif op == "6":
                print("Saliendo...")
                break
            else:
                print("Opción inválida")

if __name__ == "__main__":
    menu = Menu()
    menu.mostrar_menu()                                   