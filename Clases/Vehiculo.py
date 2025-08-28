class Vehiculo:
    def __init__(self, fecha_de_fabricacion, VINChasis, VINmotor):
        self.fabrica = fecha_de_fabricacion
        self.chasis = VINChasis
        self.motor = VINmotor

    def mostrar_info(self):
        return f"la fecha de fabrica es: {self.fabrica} su chais: {self.chasis} su motor es: {self.motor}"