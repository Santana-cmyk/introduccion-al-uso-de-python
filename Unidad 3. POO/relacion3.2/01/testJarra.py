from Jarra import Jarra

jarra1 = Jarra(500)
jarra2 = Jarra(1000)

jarra1.llenar()
jarra2.llenar()
print("Jarras llenas:", jarra1, jarra2)

jarra2.vaciar()
print("Segunda jarra vacía:", jarra2)

jarra1.servir(200)
print("Primera jarra después de servir 200:", jarra1)

jarra2.llenar_desde(jarra1)
print("Después del trasvase:", jarra1, jarra2)
