from datetime import date

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Carro:
    """Clase que representa un furgon.
    Placa: Identificador del vehiculo"""
    def __init__(self,placa:str):
        self.placa = placa

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Papeles_Particular:
    """Clase que representa los papeles asociados a el carro particular."""
    def __init__(self, carro:Carro, vencimiento_soat:date, vencimiento_tecnomecanica:date, cambio_aceite:float, vencimiento_extintor:date, botiquin:bool):
        self.carro = carro
        self.vencimiento_soat = vencimiento_soat
        self.vencimiento_tecnomecanica = vencimiento_tecnomecanica
        self.cambio_aceite = cambio_aceite
        self.vencimiento_extintor = vencimiento_extintor
        self.botiquin = botiquin

    def consultar_vigencia_soat(self):
        if self.vencimiento_soat < date.today():
            return "Soat Vencido"
        return "Soat Vigente"

    def consultar_vigencia_tecnomecanica(self):
        if self.vencimiento_tecnomecanica < date.today():
            return "Tecnomecanica Vencida"
        return "Tecnomecanica Vigente"

    def consultar_prox_cambio_aceite(self):
        return f"El proximo cambio de aceite del {self.carro.placa} es en {self.cambio_aceite}km"

    def consultar_vencimiento_extintor(self):
        if self.vencimiento_extintor < date.today():
            return "Extintor Vencido"
        return "Extintor Vigente"

    def consultar_botiquin(self):
        if self.botiquin:
            return "Botiquin: ✔️"
        return "Botiquin: ❌"
    
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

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

    def consultar_vigencia_soat(self):
        if self.vencimiento_soat < date.today():
            return "Soat Vencido"
        return "Soat Vigente"

    def consultar_vigencia_tecnomecanica(self):
        if self.vencimiento_tecnomecanica < date.today():
            return "Tecnomecanica Vencida"
        return "Tecnomecanica Vigente"

    def consultar_vigencia_certiciado_tte(self):
        if self.vencimiento_certificado_tte_alimentos < date.today():
            return "Certificado de transporte de alimentos Vencido"
        return "Certificado de transporte de alimentos Vigente"

    def consultar_fecha_fumigacion(self):
        if self.fumigacion < date.today():
            return "Fumigación Vencida"
        return "Fumigación Vigente"
        
    def consultar_prox_cambio_aceite(self):
            return f"El proximo cambio de aceite del {self.carro.placa} es en {self.cambio_aceite}km"

    def consultar_vencimiento_extintor(self):
        if self.vencimiento_extintor < date.today():
            return "Extintor Vencido"
        return "Extintor Vigente"

    def consultar_botiquin(self):
        if self.botiquin:
            return "Botiquin: ✔️"
        return "Botiquin: ❌"

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Danos_Reparaciones:
    """Clase que representa los cambios o reparaciones realizados a un furgon."""
    def __init__(self, carro:Carro, parte_cambiada:str, fecha_cambio:date):
        self.carro = carro
        self.parte_cambiada = parte_cambiada
        self.fecha_cambio = fecha_cambio

    def consultar_reparacion(self):
        return (
            f"Vehículo: {self.carro.placa}\n"
            f"Parte reparada: {self.parte_cambiada}\n"
            f"Fecha de reparación: {self.fecha_cambio}"
        )

    def dias_desde_reparacion(self):
        return (date.today() - self.fecha_cambio).days

    def actualizar_parte_cambiada(self, nueva_parte: str):
        self.parte_cambiada = nueva_parte

    def actualizar_fecha_cambio(self, nueva_fecha: date):
        self.fecha_cambio = nueva_fecha

    def consultar_antiguedad_reparacion(self):
        dias = self.dias_desde_reparacion()

        if dias < 0:
            return "La fecha de reparación todavía no ha llegado."
        elif dias <= 30:
            return "Reparación reciente."
        else:
            return "Reparación de hace más de 30 días."
