class Jarra:
    def __init__(self, capacidad: int, contenido: int = 0):
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser mayor que cero")
        if contenido < 0:
            raise ValueError("El contenido no puede ser negativo")
        if contenido > capacidad:
            contenido = capacidad

        self.capacidad = capacidad
        self.contenido = contenido

    def __str__(self):
        return f"Jarra(capacidad={self.capacidad}, contenido={self.contenido})"

    def llenar(self):
        self.contenido = self.capacidad

    def vaciar(self):
        self.contenido = 0

    def servir(self, cantidad: int):
        if cantidad < 0 or cantidad > self.contenido:
            raise ValueError("La cantidad debe estar entre cero y el contenido de la jarra")
        self.contenido -= cantidad

    def llenar_desde(self, jarraOrigen: "Jarra", cantidad: int = None):
        espacio_disponible = self.capacidad - self.contenido
        if cantidad is None or cantidad > espacio_disponible:
            cantidad = espacio_disponible
        if cantidad > jarraOrigen.contenido:
            cantidad = jarraOrigen.contenido

        jarraOrigen.servir(cantidad)
        self.contenido += cantidad
