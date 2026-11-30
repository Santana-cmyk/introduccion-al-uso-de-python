from Jarra import Jarra

jarra1 = Jarra(500)
jarra2 = Jarra(1000)

# Llena ambas jarras

jarra1.llenar()
jarra2.llenar()

# Comprobación:
print("Jarras despues del llenado")
print("Jarra 1:", jarra1)
print("Jarra 2:", jarra2)

# Vacía la segunda jarra
jarra2.vaciar()

# Comprobación:
print("Se ha vaciado la jarra 2")
print("Jarra 2:", jarra2)

# Sirve 200 de la primera jarra
print("Se ha servido 200 de la primera jarra")
jarra1.servir(200)
print("Jarra 1 despues del servicio:", jarra1)

# Llena la segunda jarra desde la primera
print("Contenido de la jarra 1 antes del llenado a la segunda jarra")
print(jarra1)
print("Contenido de la jarra 2 antes de ser llenada")
print(jarra2)
jarra2.llenar_desde(jarra1, jarra2.capacidad)

print("Despues de las acciones")
print("Jarra 1:", jarra1)
print("Jarra 2:", jarra2)
