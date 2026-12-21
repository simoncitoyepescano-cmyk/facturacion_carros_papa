from datetime import date

class Carro:
    """Clase que representa un furgon.
    Placa: Identificador del vehiculo"""
    def __init__(self,placa:str):
        self.placa = placa

class Papeles_Particular:
    """Clase que representa los papeles asociados a el carro particular."""
    def __init__(self, carro:Carro, vencimiento_soat:date, vencimiento_tecnomecanica:date, cambio_aceite:float, vencimiento_extintor:date, botiquin:bool):
        self.carro = carro
        self.vencimiento_soat = vencimiento_soat
        self.vencimiento_tecnomecanica = vencimiento_tecnomecanica
        self.cambio_aceite = cambio_aceite
        self.vencimiento_extintor = vencimiento_extintor
        self.botiquin = botiquin

class Papeles_Furgones:
    """Clase que representa los papeles asociados a un furgon."""
    def __init__(self, carro:Carro, vencimiento_soat:date, vencimiento_tecnomecanica:date, vencimiento_certificado_tte_alimentos:date, fumigacion:date, cambio_aceite:float, vencimiento_extintor:date, botiquin:bool):
        self.carro = carro
        self.vencimiento_soat = vencimiento_soat
        self.vencimiento_tecnomecanica = vencimiento_tecnomecanica
        self.vencimiento_certificado_tte_alimentos = vencimiento_certificado_tte_alimentos
        self.fumigacion = fumigacion
        self.cambio_aceite = cambio_aceite
        self.vencimiento_extintor = vencimiento_extintor
        self.botiquin = botiquin

class Danos_Reparaciones:
    """Clase que representa los cambios o reparaciones realizados a un furgon."""
    def __init__(self, carro:Carro, parte_cambiada:str, fecha_cambio:date):
        self.carro = carro
        self.parte_cambiada = parte_cambiada
        self.fecha_cambio = fecha_cambio

