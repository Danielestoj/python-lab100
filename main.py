# Python

"""Ejercicio 1: Traductor JS→Python"""
"""
/ JavaScript
function procesarPedidos(pedidos) {
  const activos = pedidos.filter(p => p.activo === true)
  const totales = activos.map(p => ({
    id: p.id,
    total: p.precio * p.cantidad
  }))
  const suma = totales.reduce((acc, p) => acc + p.total, 0)
  return { pedidos: totales, suma }
}

const pedidos = [
  { id: 1, precio: 10, cantidad: 3, activo: true },
  { id: 2, precio: 5, cantidad: 2, activo: false },
  { id: 3, precio: 20, cantidad: 1, activo: true }
]

console.log(procesarPedidos(pedidos))
"""
def procesar_pedidos(pedidos):
    # Filtrar pedidos activos
    activos = [p for p in pedidos if p["activo"] is True]
    # Calcular totales
    totales = [
        {
            "id": p["id"],
            "total": p["precio"] * p["cantidad"]
        }
        for p in activos
    ]
    # Sumar todos los totales
    suma = sum(p["total"] for p in totales)

    return {
        "pedidos": totales,
        "suma": suma
    }


pedidos = [
    {"id": 1, "precio": 10, "cantidad": 3, "activo": True},
    {"id": 2, "precio": 5, "cantidad": 2, "activo": False},
    {"id": 3, "precio": 20, "cantidad": 1, "activo": True}
]

print(procesar_pedidos(pedidos))


""" Ejercicio 2: Analizador de texto """

def analizar_texto(texto):
    palabras = texto.split()
    num_palabras = len(palabras)
    num_caracteres = len(texto)
    return num_palabras, num_caracteres


"""Ejercicio 3: Gestor de contactos"""

contactos = []

def agregar_contacto(nombre, telefono, email=None):
    # añade al listado, evita duplicados por nombre
    for contacto in contactos:
        if contacto["nombre"] == nombre:
            return False  # Contacto ya existe
        else:
            contactos.append({"nombre": nombre, "telefono": telefono, "email": email})
            return True  # Contacto agregado

def buscar_contacto(nombre):
    # devuelve el contacto o None si no existe
    for contacto in contactos:
        if contacto["nombre"] == nombre:
            return contacto
    return None

def listar_contactos():
    # imprime todos los contactos ordenados por nombre
    for contacto in sorted(contactos, key=lambda x: x["nombre"]):
        print(contacto)

def eliminar_contacto(nombre):
    # elimina por nombre, devuelve True/False
    for contacto in contactos:
        if contacto["nombre"] == nombre:
            contactos.remove(contacto)
            return True  # Contacto eliminado
    return False  # Contacto no encontrado

""" Ejercicio 4: Módulo de utilidades matemáticas """