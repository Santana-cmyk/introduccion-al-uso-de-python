from Tarjeta import Tarjeta


class TarjetaCredito(Tarjeta):
    def __init__(self, titular: str, limite_credito, saldo: int = 0, deuda_acumulada: int = 0):
        super().__init__(titular, saldo)
        self.limite_credito = limite_credito
        self.deuda_acumulada = deuda_acumulada

    def posponer_pago(self, cantidad: float):
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")
        if self.deuda_acumulada + cantidad > self.limite_credito:
            raise ValueError("Se supera el límite de crédito")
        self.deuda_acumulada += cantidad

    def pagar_deudas(self):
        self.pagar(self.deuda_acumulada)
        self.deuda_acumulada = 0
