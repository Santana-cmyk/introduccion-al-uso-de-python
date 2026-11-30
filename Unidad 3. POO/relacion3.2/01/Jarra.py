class Jarra:
    def __init__(self, capacidad: int, contenido: int = 0):
        if capacidad < 0:
            raise ValueError("La capacidad no puedes ser negativa")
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
        if cantidad > self.capacidad:
            raise ValueError("No se puede servir una cantidad superior a la propia capacidad de la jarra")
        else:
            self.contenido -= cantidad

    def llenar_desde(self, jarraOrigen: "Jarra", cantidad: int):
        espacio_disponible = self.capacidad - self.contenido

        if cantidad > jarraOrigen.contenido:
            cantidad = jarraOrigen.contenido

        if cantidad > espacio_disponible:
            cantidad = espacio_disponible

        jarraOrigen.contenido -= cantidad
        self.contenido += cantidad




