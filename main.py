
import sys
from modelos.producto import Producto
from servicios.inventario import Inventario

def leer_entero(mensaje):
    """Función auxiliar para validar entradas de números enteros."""
    while True:
        try:
            valor = int(input(mensaje))
            return valor
        except ValueError:
            print("Error: Por favor, ingrese un número entero válido.")

def leer_flotante(mensaje):
    """Función auxiliar para validar entradas de números decimales."""
    while True:
        try:
            valor = float(input(mensaje))
            return valor
        except ValueError:
            print("Error: Por favor, ingrese un número decimal válido.")

def mostrar_menu():
    print("   SISTEMA DE GESTIÓN DE INVENTARIOS")
    print("1. Añadir nuevo producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto por nombre")
    print("5. Mostrar todos los productos")
    print("6. Salir del sistema")
    
def main():
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            print("\n--- AÑADIR PRODUCTO ---")
            id_prod = input("Ingrese el ID del producto: ")
            nombre = input("Ingrese el nombre del producto: ")
            cantidad = leer_entero("Ingrese la cantidad en stock: ")
            precio = leer_flotante("Ingrese el precio del producto: ")
            
            nuevo_producto = Producto(id_prod, nombre, cantidad, precio)
            exito, mensaje = inventario.agregar_producto(nuevo_producto)
            print(mensaje)

        elif opcion == '2':
            print("\n--- ELIMINAR PRODUCTO ---")
            id_prod = input("Ingrese el ID del producto a eliminar: ")
            exito, mensaje = inventario.eliminar_producto(id_prod)
            print(mensaje)

        elif opcion == '3':
            print("\n--- ACTUALIZAR PRODUCTO ---")
            id_prod = input("Ingrese el ID del producto a actualizar: ")
            
            # Se permite dejar el campo en blanco si no se desea actualizar
            str_cantidad = input("Ingrese nueva cantidad (deje en blanco para no cambiar): ")
            str_precio = input("Ingrese nuevo precio (deje en blanco para no cambiar): ")
            
            nueva_cantidad = int(str_cantidad) if str_cantidad.strip() else None
            nuevo_precio = float(str_precio) if str_precio.strip() else None
            
            if nueva_cantidad is None and nuevo_precio is None:
                print("No se realizaron cambios.")
            else:
                exito, mensaje = inventario.actualizar_producto(id_prod, nueva_cantidad, nuevo_precio)
                print(mensaje)

        elif opcion == '4':
            print("\n--- BUSCAR PRODUCTO ---")
            nombre_buscar = input("Ingrese el nombre a buscar: ")
            resultados = inventario.buscar_producto(nombre_buscar)
            
            if resultados:
                print(f"\nSe encontraron {len(resultados)} coincidencia(s):")
                for p in resultados:
                    print(p) # Llama automáticamente al método __str__ de la clase Producto
            else:
                print("No se encontraron productos con ese nombre.")

        elif opcion == '5':
            print("\n--- LISTA DE INVENTARIO ---")
            productos = inventario.obtener_todos()
            if not productos:
                print("El inventario está vacío.")
            else:
                for p in productos:
                    print(p)

        elif opcion == '6':
            print("\nSaliendo del sistema... ¡Hasta luego!")
            sys.exit()

        else:
            print("\nError: Opción no válida. Por favor, seleccione un número del 1 al 6.")

if __name__ == "__main__":
    main()