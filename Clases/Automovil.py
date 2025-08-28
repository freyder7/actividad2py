from Clases.Vehiculo import*

class Automovil(Vehiculo):
    def __init__(self, fecha_de_fabricacion, VINChasis, VINmotor, marca, modelo, precio):
        super().__init__(fecha_de_fabricacion, VINChasis, VINmotor)
        self.marca = marca
        self.modelo = modelo
        self.precio = precio

    def mostrar_info(self):
        info_vehiculo = super().mostrar_info()
        return f"{info_vehiculo} Marca: {self.marca}, Modelo: {self.modelo}, precio: {self.precio}"