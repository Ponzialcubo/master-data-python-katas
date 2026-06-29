# ============================================================
# PROYECTO LÓGICA: Katas de Python
# Máster en Análisis de Datos — Módulo 2: Python
# ============================================================

from functools import reduce
import math

# ---------------------------------------------------------------------------
# Ejercicio 1: Frecuencia de cada letra en una cadena (sin contar espacios)
# ---------------------------------------------------------------------------
def frecuencia_letras(cadena):
    cadena = cadena.replace(" ", "").lower()
    frecuencias = {}
    for letra in cadena:
        frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias

print(frecuencia_letras("Hola Mundo"))


# ---------------------------------------------------------------------------
# Ejercicio 2: Nueva lista con el doble de cada valor usando map()
# ---------------------------------------------------------------------------
def doblar_lista(numeros):
    return list(map(lambda x: x * 2, numeros))

print(doblar_lista([1, 2, 3, 4, 5]))


# ---------------------------------------------------------------------------
# Ejercicio 3: Palabras de una lista que contienen una palabra objetivo
# ---------------------------------------------------------------------------
def palabras_que_contienen(lista_palabras, objetivo):
    return [palabra for palabra in lista_palabras if objetivo in palabra]

print(palabras_que_contienen(["programar", "programa", "grama", "hola"], "grama"))


# ---------------------------------------------------------------------------
# Ejercicio 4: Diferencia entre valores de dos listas usando map()
# ---------------------------------------------------------------------------
def diferencia_listas(lista1, lista2):
    return list(map(lambda a, b: a - b, lista1, lista2))

print(diferencia_listas([10, 20, 30], [1, 5, 10]))


# ---------------------------------------------------------------------------
# Ejercicio 5: Media de una lista y estado aprobado/suspenso
# ---------------------------------------------------------------------------
def calcular_media_estado(numeros, nota_aprobado=5):
    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)

print(calcular_media_estado([4, 6, 7, 5]))
print(calcular_media_estado([2, 3, 1]))


# ---------------------------------------------------------------------------
# Ejercicio 6: Factorial de un número de manera recursiva
# ---------------------------------------------------------------------------
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))


# ---------------------------------------------------------------------------
# Ejercicio 7: Convertir lista de tuplas a lista de strings usando map()
# ---------------------------------------------------------------------------
def tuplas_a_strings(lista_tuplas):
    return list(map(lambda t: str(t), lista_tuplas))

print(tuplas_a_strings([(1, 2), (3, 4), (5, 6)]))


# ---------------------------------------------------------------------------
# Ejercicio 8: Dividir dos números con manejo de excepciones
# ---------------------------------------------------------------------------
def dividir_numeros():
    try:
        a = float(input("Introduce el primer número: "))
        b = float(input("Introduce el segundo número: "))
        resultado = a / b
        print(f"División exitosa: {resultado}")
    except ValueError:
        print("Error: debes introducir un valor numérico.")
    except ZeroDivisionError:
        print("Error: no se puede dividir por cero.")

# dividir_numeros()  # Descomenta para ejecutar interactivamente


# ---------------------------------------------------------------------------
# Ejercicio 9: Filtrar mascotas prohibidas en España usando filter()
# ---------------------------------------------------------------------------
def filtrar_mascotas(lista_mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda m: m not in prohibidas, lista_mascotas))

print(filtrar_mascotas(["Perro", "Tigre", "Gato", "Mapache", "Conejo"]))


# ---------------------------------------------------------------------------
# Ejercicio 10: Promedio de lista con excepción personalizada si está vacía
# ---------------------------------------------------------------------------
class ListaVaciaError(Exception):
    pass

def promedio_lista(numeros):
    if not numeros:
        raise ListaVaciaError("La lista está vacía, no se puede calcular el promedio.")
    return sum(numeros) / len(numeros)

try:
    print(promedio_lista([10, 20, 30]))
    print(promedio_lista([]))
except ListaVaciaError as e:
    print(f"Error: {e}")


# ---------------------------------------------------------------------------
# Ejercicio 11: Validar edad del usuario con manejo de excepciones
# ---------------------------------------------------------------------------
def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120.")
        print(f"Edad válida: {edad}")
    except ValueError as e:
        print(f"Error: {e}")

# pedir_edad()  # Descomenta para ejecutar interactivamente


# ---------------------------------------------------------------------------
# Ejercicio 12: Longitud de cada palabra en una frase usando map()
# ---------------------------------------------------------------------------
def longitud_palabras(frase):
    return list(map(len, frase.split()))

print(longitud_palabras("Hola mundo cómo estás"))


# ---------------------------------------------------------------------------
# Ejercicio 13: Lista de tuplas (mayúscula, minúscula) sin repetidos usando map()
# ---------------------------------------------------------------------------
def mayusculas_minusculas(caracteres):
    unicos = list(dict.fromkeys(caracteres))
    return list(map(lambda c: (c.upper(), c.lower()), unicos))

print(mayusculas_minusculas(["a", "b", "a", "c", "b"]))


# ---------------------------------------------------------------------------
# Ejercicio 14: Palabras que comienzan con una letra específica usando filter()
# ---------------------------------------------------------------------------
def palabras_por_letra(lista_palabras, letra):
    return list(filter(lambda p: p.startswith(letra), lista_palabras))

print(palabras_por_letra(["manzana", "melón", "pera", "mango", "uva"], "m"))


# ---------------------------------------------------------------------------
# Ejercicio 15: Lambda que suma 3 a cada número de una lista
# ---------------------------------------------------------------------------
sumar_tres = lambda lista: list(map(lambda x: x + 3, lista))

print(sumar_tres([1, 2, 3, 4]))


# ---------------------------------------------------------------------------
# Ejercicio 16: Palabras más largas que n usando filter()
# ---------------------------------------------------------------------------
def palabras_mas_largas(cadena, n):
    return list(filter(lambda p: len(p) > n, cadena.split()))

print(palabras_mas_largas("el cielo es muy azul hoy", 3))


# ---------------------------------------------------------------------------
# Ejercicio 17: Lista de dígitos a número usando reduce()
# ---------------------------------------------------------------------------
def digitos_a_numero(digitos):
    return reduce(lambda acc, d: acc * 10 + d, digitos)

print(digitos_a_numero([5, 7, 2]))


# ---------------------------------------------------------------------------
# Ejercicio 18: Filtrar estudiantes con calificación >= 90 usando filter()
# ---------------------------------------------------------------------------
estudiantes = [
    {"nombre": "Ana", "edad": 22, "calificacion": 95},
    {"nombre": "Luis", "edad": 20, "calificacion": 78},
    {"nombre": "María", "edad": 23, "calificacion": 91},
    {"nombre": "Pedro", "edad": 21, "calificacion": 85},
]

aprobados_excelentes = list(filter(lambda e: e["calificacion"] >= 90, estudiantes))
print(aprobados_excelentes)


# ---------------------------------------------------------------------------
# Ejercicio 19: Lambda que filtra los números impares de una lista
# ---------------------------------------------------------------------------
filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))

print(filtrar_impares([1, 2, 3, 4, 5, 6, 7]))


# ---------------------------------------------------------------------------
# Ejercicio 20: Filtrar solo valores int de una lista mixta usando filter()
# ---------------------------------------------------------------------------
def solo_enteros(lista):
    return list(filter(lambda x: isinstance(x, int), lista))

print(solo_enteros([1, "hola", 2, "mundo", 3, 4.5, 5]))


# ---------------------------------------------------------------------------
# Ejercicio 21: Lambda que calcula el cubo de un número
# ---------------------------------------------------------------------------
cubo = lambda x: x ** 3

print(cubo(4))


# ---------------------------------------------------------------------------
# Ejercicio 22: Producto total de una lista usando reduce()
# ---------------------------------------------------------------------------
def producto_lista(numeros):
    return reduce(lambda a, b: a * b, numeros)

print(producto_lista([1, 2, 3, 4, 5]))


# ---------------------------------------------------------------------------
# Ejercicio 23: Concatenar lista de palabras usando reduce()
# ---------------------------------------------------------------------------
def concatenar_palabras(palabras):
    return reduce(lambda a, b: a + " " + b, palabras)

print(concatenar_palabras(["Hola", "qué", "tal", "estás"]))


# ---------------------------------------------------------------------------
# Ejercicio 24: Diferencia total de una lista usando reduce()
# ---------------------------------------------------------------------------
def diferencia_total(numeros):
    return reduce(lambda a, b: a - b, numeros)

print(diferencia_total([100, 10, 5, 3]))


# ---------------------------------------------------------------------------
# Ejercicio 25: Contar el número de caracteres en una cadena
# ---------------------------------------------------------------------------
def contar_caracteres(cadena):
    return len(cadena)

print(contar_caracteres("Hola mundo"))


# ---------------------------------------------------------------------------
# Ejercicio 26: Lambda que calcula el resto de la división entre dos números
# ---------------------------------------------------------------------------
resto_division = lambda a, b: a % b

print(resto_division(17, 5))


# ---------------------------------------------------------------------------
# Ejercicio 27: Promedio de una lista de números
# ---------------------------------------------------------------------------
def promedio(numeros):
    return sum(numeros) / len(numeros)

print(promedio([10, 20, 30, 40]))


# ---------------------------------------------------------------------------
# Ejercicio 28: Primer elemento duplicado en una lista
# ---------------------------------------------------------------------------
def primer_duplicado(lista):
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None

print(primer_duplicado([1, 3, 4, 2, 3, 5, 1]))


# ---------------------------------------------------------------------------
# Ejercicio 29: Enmascarar una variable dejando solo los últimos 4 caracteres
# ---------------------------------------------------------------------------
def enmascarar(valor):
    cadena = str(valor)
    return "#" * (len(cadena) - 4) + cadena[-4:]

print(enmascarar(1234567890))
print(enmascarar("mi_contraseña_secreta"))


# ---------------------------------------------------------------------------
# Ejercicio 30: Determinar si dos palabras son anagramas
# ---------------------------------------------------------------------------
def son_anagramas(palabra1, palabra2):
    return sorted(palabra1.lower()) == sorted(palabra2.lower())

print(son_anagramas("amor", "roma"))
print(son_anagramas("hola", "adios"))


# ---------------------------------------------------------------------------
# Ejercicio 31: Buscar un nombre en una lista, lanzar excepción si no existe
# ---------------------------------------------------------------------------
def buscar_nombre():
    nombres = input("Introduce una lista de nombres separados por comas: ").split(",")
    nombres = [n.strip() for n in nombres]
    nombre_buscado = input("Introduce el nombre a buscar: ").strip()
    if nombre_buscado in nombres:
        print(f"'{nombre_buscado}' fue encontrado en la lista.")
    else:
        raise Exception(f"'{nombre_buscado}' no está en la lista.")

# buscar_nombre()  # Descomenta para ejecutar interactivamente


# ---------------------------------------------------------------------------
# Ejercicio 32: Buscar puesto de un empleado en una lista
# ---------------------------------------------------------------------------
def buscar_empleado(nombre_completo, lista_empleados):
    for empleado in lista_empleados:
        if empleado["nombre"] == nombre_completo:
            return empleado["puesto"]
    return "Esta persona no trabaja aquí."

empleados = [
    {"nombre": "Ana García", "puesto": "Desarrolladora"},
    {"nombre": "Luis Martínez", "puesto": "Analista"},
]
print(buscar_empleado("Ana García", empleados))
print(buscar_empleado("Pedro Pérez", empleados))


# ---------------------------------------------------------------------------
# Ejercicio 33: Lambda que suma elementos correspondientes de dos listas
# ---------------------------------------------------------------------------
sumar_listas = lambda l1, l2: list(map(lambda a, b: a + b, l1, l2))

print(sumar_listas([1, 2, 3], [10, 20, 30]))


# ---------------------------------------------------------------------------
# Ejercicio 34: Clase Arbol
# ---------------------------------------------------------------------------
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            raise IndexError("Posición de rama no válida.")

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas,
        }

# Caso de uso
arbol = Arbol()
arbol.crecer_tronco()
arbol.nueva_rama()
arbol.crecer_ramas()
arbol.nueva_rama()
arbol.nueva_rama()
arbol.quitar_rama(2)
print(arbol.info_arbol())


# ---------------------------------------------------------------------------
# Ejercicio 36: Clase UsuarioBanco
# ---------------------------------------------------------------------------
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise Exception(f"{self.nombre} no tiene cuenta corriente.")
        if cantidad > self.saldo:
            raise Exception(f"Saldo insuficiente. Saldo actual: {self.saldo}")
        self.saldo -= cantidad
        print(f"{self.nombre} retiró {cantidad}. Saldo restante: {self.saldo}")

    def transferir_dinero(self, otro_usuario, cantidad):
        if not otro_usuario.cuenta_corriente:
            raise Exception(f"{otro_usuario.nombre} no tiene cuenta corriente.")
        if cantidad > otro_usuario.saldo:
            raise Exception(f"Saldo insuficiente en la cuenta de {otro_usuario.nombre}.")
        otro_usuario.saldo -= cantidad
        self.saldo += cantidad
        print(f"Transferencia de {cantidad} de {otro_usuario.nombre} a {self.nombre}. Saldo {self.nombre}: {self.saldo}")

    def agregar_dinero(self, cantidad):
        self.saldo += cantidad
        print(f"{self.nombre} añadió {cantidad}. Saldo actual: {self.saldo}")

# Caso de uso
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)
bob.agregar_dinero(20)
alicia.transferir_dinero(bob, 80)
alicia.retirar_dinero(50)


# ---------------------------------------------------------------------------
# Ejercicio 37: Función procesar_texto
# ---------------------------------------------------------------------------
def contar_palabras(texto):
    conteo = {}
    for palabra in texto.lower().split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo

def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto, palabra):
    return " ".join(w for w in texto.split() if w.lower() != palabra.lower())

def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        return eliminar_palabra(texto, args[0])
    else:
        raise ValueError("Opción no válida. Usa 'contar', 'reemplazar' o 'eliminar'.")

texto = "el perro come y el gato también come"
print(procesar_texto(texto, "contar"))
print(procesar_texto(texto, "reemplazar", "perro", "pájaro"))
print(procesar_texto(texto, "eliminar", "come"))


# ---------------------------------------------------------------------------
# Ejercicio 38: Determinar si es de día, tarde o noche según la hora
# ---------------------------------------------------------------------------
def momento_del_dia(hora):
    if 6 <= hora < 14:
        return "Es de día."
    elif 14 <= hora < 21:
        return "Es de tarde."
    else:
        return "Es de noche."

print(momento_del_dia(10))
print(momento_del_dia(16))
print(momento_del_dia(23))


# ---------------------------------------------------------------------------
# Ejercicio 39: Calificación en texto según nota numérica
# ---------------------------------------------------------------------------
def calificacion_texto(nota):
    if 0 <= nota <= 69:
        return "Insuficiente"
    elif 70 <= nota <= 79:
        return "Bien"
    elif 80 <= nota <= 89:
        return "Muy bien"
    elif 90 <= nota <= 100:
        return "Excelente"
    else:
        return "Nota fuera de rango."

print(calificacion_texto(55))
print(calificacion_texto(75))
print(calificacion_texto(88))
print(calificacion_texto(95))


# ---------------------------------------------------------------------------
# Ejercicio 40: Calcular el área de una figura geométrica
# ---------------------------------------------------------------------------
def calcular_area(figura, datos):
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        radio = datos[0]
        return math.pi * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    else:
        raise ValueError("Figura no reconocida.")

print(calcular_area("rectangulo", (5, 3)))
print(calcular_area("circulo", (7,)))
print(calcular_area("triangulo", (6, 4)))


# ---------------------------------------------------------------------------
# Ejercicio 41: Precio final con descuento por cupón
# ---------------------------------------------------------------------------
def calcular_precio_final():
    try:
        precio = float(input("Introduce el precio original del artículo: "))
        tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()
        if tiene_cupon == "sí" or tiene_cupon == "si":
            descuento = float(input("Introduce el valor del cupón de descuento: "))
            if descuento > 0:
                precio_final = precio - descuento
                print(f"Descuento aplicado: {descuento}€. Precio final: {precio_final:.2f}€")
            else:
                print(f"Cupón no válido. Precio final sin descuento: {precio:.2f}€")
        else:
            print(f"Precio final sin descuento: {precio:.2f}€")
    except ValueError:
        print("Error: introduce un valor numérico válido.")

# calcular_precio_final()  # Descomenta para ejecutar interactivamente
