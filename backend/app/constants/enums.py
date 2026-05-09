from enum import Enum


class NivelDificultad(str, Enum):
    """Niveles de dificultad de conceptos y ejercicios"""
    BASICO = "basico"
    INTERMEDIO = "intermedio"
    AVANZADO = "avanzado"


class TipoEjercicio(str, Enum):
    """Tipos de ejercicios"""
    MULTIPLE_CHOICE = "multiple_choice"
    ABIERTA = "abierta"
    CASO_PRACTIO = "caso_practico"
    JURISDISPRUDENCIA = "jurisdisprudencia"


class EstadoProgreso(str, Enum):
    """Progreso de los ejercicios y examenes"""
    NO_INICIADO = "no_iniciado"
    EN_PROGRESO = "en_progreso"
    REVISAR = "revisar"
    DOMINADO = "dominado"


class TipoRelacion(str, Enum):
    """Relacion que tenemos con el temario"""
    PREREQUISITO = "prerequisito"
    REFUERZA = "refuerza"
    RELACIONADO = "relacionado"
    ESPECIALIZA = "especializa"
