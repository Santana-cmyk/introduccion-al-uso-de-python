from Punto import Punto
from Segmento import Segmento

puntoA = Punto(3, 4)
puntoB = Punto(3, -3)
segmento = Segmento(puntoA, puntoB)

print(segmento)
print("Longitud:", segmento.longitud())
