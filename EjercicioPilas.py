# Ejercicio: Historial de Navegación Web

class NavegadorWeb:
    def __init__(self):
        # La pila del historial se representará con una lista
        self.historial = []

    def visitar_pagina(self, pagina):
        #Agrega una nueva página al historial. Esto equivale a hacer push en la pila.
        
        self.historial.append(pagina)
        print(f"Visitaste: {pagina}")

    def regresar(self):
        #Regresa a la página anterior

        if len(self.historial) <= 1:
            print("No hay páginas anteriores para regresar.")
        else:
            pagina_actual = self.historial.pop()  # Elimina la última página visitada
            print(f"Regresaste desde {pagina_actual} a {self.historial[-1]}")

    def mostrar_historial(self):
        #Muestra el historial de navegación completo.

        if not self.historial:
            print("El historial está vacío.")
        else:
            print("\n Historial de navegación:")
            for pagina in self.historial:
                print(" -", pagina)


def menu_navegador():
    navegador = NavegadorWeb()

    while True:
        print("\n===== MENÚ – NAVEGADOR WEB =====")
        print("1. Visitar nueva página")
        print("2. Regresar a la página anterior")
        print("3. Mostrar historial")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            pagina = input("Ingrese la URL de la página: ")
            navegador.visitar_pagina(pagina)

        elif opcion == "2":
            navegador.regresar()

        elif opcion == "3":
            navegador.mostrar_historial()

        elif opcion == "4":
            print("Saliendo del menú del navegador...")
            break

        else:
            print("Opción inválida, intente de nuevo.")


# Ejecutar el menú del navegador
menu_navegador()
