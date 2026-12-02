from CuerpoGeometrico import CuerpoGeometrico


class Cubo(CuerpoGeometrico):
    def __init__(self, lado: int = 1):
        self.lado = lado

    def __str__(self):
        return f"Cubo(Lado = {self.lado})"

    def volumen(self):
        return self.lado ** 3

    def superficie(self):
        return 6 * self.lado ** 2
