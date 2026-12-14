# Variables: sin declarar el tipo
capital = 1000        # int
tipo = 3.5            # float
nombre = "Abel"       # str

# input() siempre devuelve texto: hay que convertirlo
edad = int(input("Edad: "))
sueldo = float(input("Sueldo: "))

# Operadores utiles

print(2 ** 10)  # potencia: 1024
print(17 // 5)  # división entera: 3
print(17 % 5)   # módulo: 2

# Condicionales (la indentación es obligatoria, no hay llaves)
if edad < 18:
    print("Menor")
elif edad < 65:
    print("Adulto")
else:
    print("Jubilado")

# Bucles
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

contador = 0
while contador < 3:
    contador += 1

# Funciones, con argumento por defecto
def saludar(nombre, saludo="Hola"):
    return f"{saludo}, {nombre}"

print(saludar("Abel"))