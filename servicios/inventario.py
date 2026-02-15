from modelos.producto import Producto

class Inventario:
    """
    Clase que gestiona una colección de productos.
    """
    def __init__(self):
        # Estructura principal de almacenamiento en memoria
        self.productos = []

    def agregar_producto(self, producto):
        # Validar que el ID no exista previamente
        for p in self.productos:
            if p.get_id() == producto.get_id():
                return False, "Error: Ya existe un producto con ese ID."
        
        self.productos.append(producto)
        return True, "Producto añadido con éxito."

    def eliminar_producto(self, id_producto):
        # Buscar el producto por ID y eliminarlo
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                return True, "Producto eliminado con éxito."
        return False, "Error: Producto no encontrado."

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        # Buscar producto y actualizar los campos que se hayan proporcionado
        for p in self.productos:
            if p.get_id() == id_producto:
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)
                return True, "Producto actualizado con éxito."
        return False, "Error: Producto no encontrado."

    def buscar_producto(self, nombre_parcial):
        # Búsqueda insensible a mayúsculas/minúsculas permitiendo coincidencias parciales
        resultados = []
        termino_busqueda = nombre_parcial.lower()
        for p in self.productos:
            if termino_busqueda in p.get_nombre().lower():
                resultados.append(p)
        return resultados

    def obtener_todos(self):
        # Devuelve la lista completa de productos
        return self.productos