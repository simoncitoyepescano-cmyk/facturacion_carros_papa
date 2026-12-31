from datetime import date, timedelta
from dateutil.relativedelta import relativedelta

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Carro:
    """Clase que representa un furgon.
    Placa: Identificador del vehiculo"""
    def __init__(self,placa:str):
        self.placa = placa

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Papeles:
    """Clase que engloba furgones y particulares"""
    def __init__(self, carro: Carro, vencimiento_soat: date,vencimiento_tecnomecanica: date,cambio_aceite: float,vencimiento_extintor: date, botiquin: bool):
        self.carro = carro
        self.vencimiento_soat = vencimiento_soat
        self.vencimiento_tecnomecanica = vencimiento_tecnomecanica
        self.cambio_aceite = cambio_aceite
        self.vencimiento_extintor = vencimiento_extintor
        self.botiquin = botiquin

    #TIEMPO RESTANTE A VENCER
    def tiempo_vencimiento_soat(self):
        diferencia = self.vencimiento_soat - date.today()
        tiempo = relativedelta(self.vencimiento_soat, date.today())
        return (f"Tiempo restante para vencer el SOAT:\n Años: {tiempo.years}\n Meses: {tiempo.months}\n Días: {tiempo.days}\n Días totales: {diferencia.days}")

    def tiempo_vencimiento_tecnomecanica(self):
        diferencia = self.vencimiento_tecnomecanica - date.today()
        tiempo = relativedelta(self.vencimiento_tecnomecanica, date.today())
        return (f"Tiempo restante para vencer la TECNOMECANICA:\n Años: {tiempo.years}\n Meses: {tiempo.months}\n Días: {tiempo.days}\n Días totales: {diferencia.days}")
    
    def tiempo_vencimiento_extintor(self):
        diferencia = self.vencimiento_extintor - date.today()
        tiempo = relativedelta(self.vencimiento_extintor, date.today())
        return (f"Tiempo restante para vencer el EXTINTOR:\n Años: {tiempo.years}\n Meses: {tiempo.months}\n Días: {tiempo.days}\n Días totales: {diferencia.days}")
    
    #VIGENCIAS
    def consultar_vigencia_soat(self):
        if self.vencimiento_soat <= date.today():
            return "Soat Vencido"
        return "Soat Vigente"

    def consultar_vigencia_tecnomecanica(self):
        if self.vencimiento_tecnomecanica <= date.today():
            return "Tecnomecanica Vencida"
        return "Tecnomecanica Vigente"
        
    def consultar_prox_cambio_aceite(self):
        return f"El proximo cambio de aceite del {self.carro.placa} es en {self.cambio_aceite}km"

    def consultar_km_restantes(self,km_actual: int):
        km_restantes = self.cambio_aceite - km_actual 
        return f"Los km restantes para el cambio de aceite son: {km_restantes}"
    
    def consultar_vencimiento_extintor(self):
        if self.vencimiento_extintor <= date.today():
            return "Extintor Vencido"
        return "Extintor Vigente"

    def consultar_botiquin(self):
        if self.botiquin:
            return "Botiquin: ✔️"
        return "Botiquin: ❌"

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Papeles_Particular(Papeles):
    """Clase que representa los papeles asociados a el carro particular."""
    pass

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Papeles_Furgones(Papeles):
    """Clase que representa los papeles asociados a un furgon."""
    def __init__(self, carro:Carro, vencimiento_soat:date, vencimiento_tecnomecanica:date, vencimiento_certificado_tte_alimentos:date, fumigacion:date, cambio_aceite:float, vencimiento_extintor:date, botiquin:bool):
        super().__init__(carro,vencimiento_soat,vencimiento_tecnomecanica,cambio_aceite,vencimiento_extintor,botiquin)

        self.vencimiento_certificado_tte_alimentos = vencimiento_certificado_tte_alimentos
        self.fumigacion = fumigacion

    #TIEMPO RESTANTE A VENCER
    def tiempo_vencimiento_certificado_tte_alimentos(self):
        diferencia = self.vencimiento_certificado_tte_alimentos - date.today()
        tiempo = relativedelta(self.vencimiento_certificado_tte_alimentos, date.today())
        return (f"Tiempo restante para vencer el CERTIFICADO DE ALIMENTOS:\n Años: {tiempo.years}\n Meses: {tiempo.months}\n Días: {tiempo.days}\n Días totales: {diferencia.days}")

    def tiempo_fumigacion(self):
        diferencia = self.fumigacion - date.today()
        tiempo = relativedelta(self.fumigacion, date.today())
        return (f"Tiempo restante para vencer la FUMIGACION:\n Años: {tiempo.years}\n Meses: {tiempo.months}\n Días: {tiempo.days}\n Días totales: {diferencia.days}")
    
    #VIGENCIAS
    def consultar_vigencia_certificado_tte(self):
        if self.vencimiento_certificado_tte_alimentos <= date.today():
            return "Certificado de transporte de alimentos Vencido"
        return "Certificado de transporte de alimentos Vigente"

    def consultar_fecha_fumigacion(self):
        if self.fumigacion <= date.today():
            return "Fumigación Pendiente"
        return "Fumigación Programada"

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

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Viaje:
    def __init__(self, carro:Carro, empresa:str, lugar_del_viaje:str):
        self.carro = carro
        self.empresa = empresa
        self.lugar_del_viaje = lugar_del_viaje
        self.fecha_viaje = date.today() + timedelta(days=1)

    def consultar_viaje_por_carro(self, carro: Carro):
        if self.carro.placa == carro.placa:
            return (
                f"Vehículo: {self.carro.placa}\n"
                f"Empresa: {self.empresa}\n"
                f"Lugar del viaje: {self.lugar_del_viaje}\n"
                f"Fecha: {self.fecha_viaje}"
            )
        return "No hay viajes programados para este vehículo."

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Programacion:
    def __init__(self):
        self.viajes: list[Viaje] = []
    
    def agregar_viaje(self, viaje: Viaje):
        self.viajes.append(viaje)
    
    def consultar_viaje_por_fecha(self, fecha: date):
        viajes_por_fecha_totales = []

        for viaje in self.viajes:
            if viaje.fecha_viaje == fecha:
                viajes_por_fecha_totales.append(viaje)

        if len(viajes_por_fecha_totales) == 0:
            return "No hay viajes programados para esa fecha."

        return viajes_por_fecha_totales

    def consultar_viaje_por_carro(self, carro: Carro):
        viajes_por_carro = []

        for viaje in self.viajes:
            if viaje.carro.placa == carro.placa:
                viajes_por_carro.append(viaje)

        if len(viajes_por_carro) == 0:
            return "No hay viajes programados para ese vehículo."

        return viajes_por_carro