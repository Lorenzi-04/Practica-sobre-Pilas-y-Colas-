from collections import deque 

# Ejercicio: Sistema de Atención al Cliente en un Banco

class Banco:
    def __init__(self):
        # Creamos una cola de clientes utilizando deque
        self.cola_clientes = deque()

    def agregar_cliente(self, nombre):
        #Agrega un cliente al final de la cola.

        self.cola_clientes.append(nombre)
        print(f"Cliente agregado: {nombre}")

    def atender_cliente(self):
        #Atiende al cliente que llegó primero.
    
        if not self.cola_clientes:
            print("No hay clientes para atender.")
        else:
            cliente = self.cola_clientes.popleft()
            print(f"Atendiendo al cliente: {cliente}")

    def mostrar_cola(self):
        #Muestra la lista de clientes esperando. Se recorre la cola tal cual fue ingresada.

        if not self.cola_clientes:
            print("No hay clientes en espera.")
        else:
            print("\n Clientes en espera:")
            for cliente in self.cola_clientes:
                print(" -", cliente)


def menu_banco():

    banco = Banco()

    while True:
        print("\n===== MENÚ – BANCO =====")
        print("1. Agregar cliente a la cola")
        print("2. Atender cliente")
        print("3. Mostrar clientes en espera")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Ingrese el nombre del cliente: ")
            banco.agregar_cliente(nombre)

        elif opcion == "2":
            banco.atender_cliente()

        elif opcion == "3":
            banco.mostrar_cola()

        elif opcion == "4":
            print("Saliendo del menú del banco...")
            break

        else:
            print("Opción inválida, intente de nuevo.")


# Ejecutar el menú del banco
menu_banco()
