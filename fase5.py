print ("="*37)
print ("Gustavo Adolfo Garcia Toro".center(37))
print ("Grupo: 213022B_2201".center(37))
print ("Programa: FUNDAMENTOS DE PROGRAMACIÓN".center(37))
print ("Autoria Propia".center(37))
print ("="*37)


# ---------------------------------------------------------
# PROBLEMA 1: Evaluación del nivel de compromiso de sesiones
# ---------------------------------------------------------

# Esta función recibe duración y clics, y devuelve una clasificación.
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# ---------------------------------------------------------
# Aquí almacenaremos las sesiones ingresadas por el usuario
# Formato por fila: [ID Cliente, Duración, Clics]
# ---------------------------------------------------------
sesiones = []

print("=== Registro de Sesiones de Clientes ===")
print("Vas a ingresar 5 sesiones\n")

# Pedimos los datos al usuario y los guardamos en la matriz
for i in range(5):
    print(f"\nSesión {i+1}:")
    id_cliente = int(input("Ingrese ID del cliente: "))
    duracion = int(input("Ingrese duración (en segundos): "))
    clics = int(input("Ingrese número de clics: "))

    # Guardamos la fila completa en la matriz
    sesiones.append([id_cliente, duracion, clics])

# ---------------------------------------------------------
# Generación del informe final
# ---------------------------------------------------------
print("\n\n=== INFORME DE COMPROMISO ===")
print("---------------------------------")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    # Usamos la función para clasificar
    nivel = clasificar_compromiso(duracion, clics)

    # Mostramos el resultado
    print(f"Cliente {id_cliente}: Duración = {duracion}s, Clics = {clics} → Compromiso: {nivel}")
    
    
print("="*60)
print("Gracias por usar el sistema".center(60))
print("="*60)

input("\nPresione Enter para cerrar...")
