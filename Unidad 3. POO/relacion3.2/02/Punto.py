class Punto:
    def __init__(self, coordenadaX: int = 0, coordenadaY: int = 0):
        if coordenadaX < -100 or coordenadaX > 100:
            raise ValueError("La coordenada X debe estar entre -100 y 100")
        if coordenadaY < -100 or coordenadaY > 100:
            raise ValueError("La coordenada Y debe estar entre -100 y 100")

        self.coordenadaX = coordenadaX
        self.coordenadaY = coordenadaY

    def __str__(self):
        return f"Punto({self.coordenadaX}, {self.coordenadaY})"

    def __eq__(self, otro):
        if not isinstance(otro, Punto):
            return False
        return self.coordenadaX == otro.coordenadaX and self.coordenadaY == otro.coordenadaY
