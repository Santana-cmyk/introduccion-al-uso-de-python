from math import sqrt
from Punto import Punto


class Segmento:
    def __init__(self, puntoA=None, puntoB=None):
        if puntoA is None:
            puntoA = Punto()
        if puntoB is None:
            puntoB = Punto(1, 1)

        self.puntoA = puntoA
        self.puntoB = puntoB

    def __str__(self):
        return f"Segmento[{self.puntoA}, {self.puntoB}]"

    def longitud(self):
        diferencia_x = self.puntoB.coordenadaX - self.puntoA.coordenadaX
        diferencia_y = self.puntoB.coordenadaY - self.puntoA.coordenadaY
        return sqrt(diferencia_x ** 2 + diferencia_y ** 2)

    def __eq__(self, otro):
        if not isinstance(otro, Segmento):
            return False
        return self.puntoA == otro.puntoA and self.puntoB == otro.puntoB
