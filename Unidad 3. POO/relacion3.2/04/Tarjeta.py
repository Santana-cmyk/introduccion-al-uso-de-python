class Tarjeta:
    def __init__(self, titular: str, saldo: int = 0):
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad: float):
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= cantidad

    def recibir_ingreso(self, cantidad: float):
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")
        self.saldo += cantidad
