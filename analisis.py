import pandas as pd
import numpy as np
from collections import Counter
import matplotlib.pyplot as plt
import os
import re

# --- Mapeos y órdenes fijos ---
def mapear_sexo(valor):
    """Convierte 1→Femenino, 2→Masculino, 3→Otro."""
    if valor == 1:
        return "Femenino"
    elif valor == 2:
        return "Masculino"
    elif valor == 3:
        return "Otro"
    else:
        return str(valor)

ORDEN_SEXO = ["Femenino", "Masculino", "Otro"]

def mapear_escolaridad(valor):
    """Convierte 1→Primaria, 2→Secundaria, 3→Preuniversitario, 
       4→Superior incompleto, 5→Superior completo."""
    if valor == 1:
        return "Primaria"
    elif valor == 2:
        return "Secundaria"
    elif valor == 3:
        return "Preuniversitario"
    elif valor == 4:
        return "Superior incompleto"
    elif valor == 5:
        return "Superior completo"
    else:
        return str(valor)

ORDEN_ESCOLARIDAD = ["Primaria", "Secundaria", "Preuniversitario", 
                     "Superior incompleto", "Superior completo"]

def mapear_tiempo_residencia(valor):
    """Convierte 1→Menos de 5 años, 2→5–10 años, 3→11–20 años, 4→Más de 20 años."""
    if valor == 1:
        return "Menos de 5 años"
    elif valor == 2:
        return "5–10 años"
    elif valor == 3:
        return "11–20 años"
    elif valor == 4:
        return "Más de 20 años"
    else:
        return str(valor)

ORDEN_TIEMPO_RESIDENCIA = ["Menos de 5 años", "5–10 años", "11–20 años", "Más de 20 años"]

def mapear_vive_ambas_margenes(valor):
    """Convierte 1→Sí (margen este), 2→Sí (margen oeste), 3→No vivo cerca del arroyo."""
    if valor == 1:
        return "Sí (margen este)"
    elif valor == 2:
        return "Sí (margen oeste)"
    elif valor == 3:
        return "No vivo cerca del arroyo"
    else:
        return str(valor)

ORDEN_VIVE_AMBAS_MARGENES = ["Sí (margen este)", "Sí (margen oeste)", "No vivo cerca del arroyo"]

def mapear_afiliacion(valor):
    """Convierte 1→CDR, 2→FMC, 3→PCC, 4→UJC, 5→ANAP, 6→CTC, 7→Ninguna."""
    if valor == 1:
        return "CDR"
    elif valor == 2:
        return "FMC"
    elif valor == 3:
        return "PCC"
    elif valor == 4:
        return "UJC"
    elif valor == 5:
        return "ANAP"
    elif valor == 6:
        return "CTC"
    elif valor == 7:
        return "Ninguna"
    else:
        return str(valor)

ORDEN_AFILIACION = ["CDR", "FMC", "PCC", "UJC", "ANAP", "CTC", "Ninguna"]

def mapear_p1(valor):
    if valor == 1:
        return "Alta"
    elif valor == 2:
        return "Moderada"
    elif valor == 3:
        return "Baja"
    else:
        return str(valor)

ORDEN_P1 = ["Alta", "Moderada", "Baja"]

def mapear_p2(valor):
    """Convierte según la nueva codificación:
       1→Acumulación de residuos sólidos en las márgenes
       2→Mal olor del agua
       3→Agua de color oscuro o turbia
       4→Inundaciones en época de lluvia
       5→Presencia de animales muertos en el cauce
       6→Cría de ganado porcino cerca del arroyo
       7→Desaparición de peces, aves o reptiles
       8→Erosión de las orillas
       9→Otro:
       10→No identifica ningún problema
    """
    if valor == 1:
        return "Acumulación de residuos sólidos en las márgenes"
    elif valor == 2:
        return "Mal olor del agua"
    elif valor == 3:
        return "Agua de color oscuro o turbia"
    elif valor == 4:
        return "Inundaciones en época de lluvia"
    elif valor == 5:
        return "Presencia de animales muertos en el cauce"
    elif valor == 6:
        return "Cría de ganado porcino cerca del arroyo"
    elif valor == 7:
        return "Desaparición de peces, aves o reptiles"
    elif valor == 8:
        return "Erosión de las orillas"
    elif valor == 9:
        return "Otro:"
    elif valor == 10:
        return "No identifica ningún problema"
    else:
        return str(valor)

ORDEN_P2 = [
    "Acumulación de residuos sólidos en las márgenes",
    "Mal olor del agua",
    "Agua de color oscuro o turbia",
    "Inundaciones en época de lluvia",
    "Presencia de animales muertos en el cauce",
    "Cría de ganado porcino cerca del arroyo",
    "Desaparición de peces, aves o reptiles",
    "Erosión de las orillas",
    "Otro:",
    "No identifica ningún problema"
]

def mapear_p3(valor):
    """Convierte 1→Sí, en los últimos 6 meses, 2→Sí, pero hace más de 6 meses,
       3→No, nunca, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, en los últimos 6 meses"
    elif valor == 2:
        return "Sí, pero hace más de 6 meses"
    elif valor == 3:
        return "No, nunca"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P3 = ["Sí, en los últimos 6 meses", "Sí, pero hace más de 6 meses", 
            "No, nunca", "No sabe / No opina"]

def mapear_p4(valor):
    """Convierte 1→Sí, varios, 2→Sí, uno o dos, 3→No, no conozco ningún criadero,
       4→No sabe / No opina."""
    if valor == 1:
        return "Sí, varios"
    elif valor == 2:
        return "Sí, algunos"
    elif valor == 3:
        return "No, no conozco ningún criadero"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P4 = ["Sí, varios", "Sí, algunos", "No, no conozco ningún criadero",
            "No sabe / No opina"]

def mapear_p5(valor):
    """Convierte 1→Sí, tienen tratamiento, 2→No, no tienen tratamiento,
       3→No sé si tienen o no, 4→No conozco criaderos."""
    if valor == 1:
        return "Sí, tienen tratamiento"
    elif valor == 2:
        return "No, no tienen tratamiento"
    elif valor == 3:
        return "No sé si tienen o no"
    elif valor == 4:
        return "No conozco criaderos"
    else:
        return str(valor)

ORDEN_P5 = ["Sí, tienen tratamiento", "No, no tienen tratamiento", 
            "No sé si tienen o no", "No conozco criaderos"]

def mapear_p6(valor):
    """Convierte 1→En el contenedor de recogida municipal,
       2→En un sitio cerca de su vivienda (patio, calle, solares),
       3→En el arroyo o cerca del arroyo,
       4→En otro sitio."""
    if valor == 1:
        return "En el contenedor de recogida municipal"
    elif valor == 2:
        return "En un sitio cerca de su vivienda (patio, calle, solares)"
    elif valor == 3:
        return "En el arroyo o cerca del arroyo"
    elif valor == 4:
        return "En otro sitio"
    else:
        return str(valor)

ORDEN_P6 = [
    "En el contenedor de recogida municipal",
    "En un sitio cerca de su vivienda (patio, calle, solares)",
    "En el arroyo o cerca del arroyo",
    "En otro sitio"
]

def mapear_p7(valor):
    """Convierte 1→Sí, siempre, 2→A veces, 3→No, nunca, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, siempre"
    elif valor == 2:
        return "A veces"
    elif valor == 3:
        return "No, nunca"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P7 = ["Sí, siempre", "A veces", "No, nunca", "No sabe / No opina"]

# --- Mapeo para P8 ---
def mapear_p8(valor):
    """Convierte 1→Sí, regularmente, 2→Sí, pero ocasionalmente,
       3→No, nunca, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, regularmente"
    elif valor == 2:
        return "Sí, pero ocasionalmente"
    elif valor == 3:
        return "No, nunca"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P8 = ["Sí, regularmente", "Sí, pero ocasionalmente", 
            "No, nunca", "No sabe / No opina"]

# --- Mapeo para P9 ---
def mapear_p9(valor):
    """Convierte 1→Sí, y sé que pueden estar contaminados,
       2→Sí, pero no sé si están contaminados,
       3→No, no conocía esa información,
       4→No sabe / No opina."""
    if valor == 1:
        return "Sí, y sé que pueden estar contaminados"
    elif valor == 2:
        return "Sí, pero no sé si están contaminados"
    elif valor == 3:
        return "No, no conocía esa información"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P9 = ["Sí, y sé que pueden estar contaminados", 
            "Sí, pero no sé si están contaminados", 
            "No, no conocía esa información", 
            "No sabe / No opina"]

# --- Mapeo para P10 ---
def mapear_p10(valor):
    """Convierte 1→Sí, regularmente, 2→Sí, pero pocas veces,
       3→No, nunca, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, regularmente"
    elif valor == 2:
        return "Sí, pero pocas veces"
    elif valor == 3:
        return "No, nunca"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P10 = ["Sí, regularmente", "Sí, pero pocas veces",
             "No, nunca", "No sabe / No opina"]

# --- Mapeo para P11 ---
def mapear_p11(valor):
    """Convierte 1→Sí, mucho, 2→Sí, pero poco,
       3→No, no afecta, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, mucho"
    elif valor == 2:
        return "Sí, pero poco"
    elif valor == 3:
        return "No, no afecta"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P11 = ["Sí, mucho", "Sí, pero poco", "No, no afecta", "No sabe / No opina"]

# --- Mapeo para P12 ---
def mapear_p12(valor):
    """Convierte 1→Enfermedades gastrointestinales,
       2→Intoxicación por metales pesados,
       3→Infecciones por bacterias,
       4→No hay riesgos,
       5→No sé / No opino."""
    if valor == 1:
        return "Enfermedades gastrointestinales"
    elif valor == 2:
        return "Intoxicación por metales pesados"
    elif valor == 3:
        return "Infecciones por bacterias"
    elif valor == 4:
        return "No hay riesgos"
    elif valor == 5:
        return "No sé / No opino"
    else:
        return str(valor)

ORDEN_P12 = [
    "Enfermedades gastrointestinales",
    "Intoxicación por metales pesados",
    "Infecciones por bacterias",
    "No hay riesgos",
    "No sé / No opino"
]

# --- Mapeo para P13 ---
def mapear_p13(valor):
    """Convierte 1→Sí, muy importante, 2→Sí, pero poco importante,
       3→No es importante, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, muy importante"
    elif valor == 2:
        return "Sí, pero poco importante"
    elif valor == 3:
        return "No es importante"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P13 = ["Sí, muy importante", "Sí, pero poco importante", 
             "No es importante", "No sabe / No opina"]

# --- Mapeo para P14 ---
def mapear_p14(valor):
    """Convierte 1→Sí, la comunidad es la principal responsable,
       2→Sí, pero también lo son las empresas y el gobierno,
       3→No, la comunidad no es responsable,
       4→No sabe / No opina."""
    if valor == 1:
        return "Sí, la comunidad es la principal responsable"
    elif valor == 2:
        return "Sí, pero también lo son las empresas y el gobierno"
    elif valor == 3:
        return "No, la comunidad no es responsable"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P14 = [
    "Sí, la comunidad es la principal responsable",
    "Sí, pero también lo son las empresas y el gobierno",
    "No, la comunidad no es responsable",
    "No sabe / No opina"
]

# --- Mapeo para P15 ---
def mapear_p15(valor):
    """Convierte 1→Sí, conozco y he participado en uno,
       2→Sí, he escuchado pero no conozco bien,
       3→No, no conozco qué es."""
    if valor == 1:
        return "Sí, conozco y he participado en uno"
    elif valor == 2:
        return "Sí, he escuchado pero no conozco bien"
    elif valor == 3:
        return "No, no conozco qué es"
    else:
        return str(valor)

ORDEN_P15 = [
    "Sí, conozco y he participado en uno",
    "Sí, he escuchado pero no conozco bien",
    "No, no conozco qué es"
]

# --- Mapeo para P16 ---
def mapear_p16(valor):
    """Convierte 1→Sí, me gustaría mucho, 2→Sí, me gustaría algo,
       3→No, no me gustaría, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, me gustaría mucho"
    elif valor == 2:
        return "Sí, me gustaría algo"
    elif valor == 3:
        return "No, no me gustaría"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P16 = ["Sí, me gustaría mucho", "Sí, me gustaría algo", 
             "No, no me gustaría", "No sabe / No opina"]

# --- Mapeo para P17 ---
def mapear_p17(valor):
    """Convierte 1→Sí, estoy muy dispuesto, 2→Sí, estoy algo dispuesto,
       3→No, no estoy dispuesto, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, estoy muy dispuesto"
    elif valor == 2:
        return "Sí, estoy algo dispuesto"
    elif valor == 3:
        return "No, no estoy dispuesto"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P17 = ["Sí, estoy muy dispuesto", "Sí, estoy algo dispuesto", 
             "No, no estoy dispuesto", "No sabe / No opina"]

# --- Mapeo para P18 ---
def mapear_p18(valor):
    """Convierte 1→Jornadas de limpieza y saneamiento del arroyo,
       2→Reforestación de las márgenes,
       3→Recolección y separación de residuos sólidos,
       4→Capacitación y educación ambiental (talleres, diplomados),
       5→Monitoreo comunitario de calidad del agua,
       6→Participación en el Consejo de Agua (toma de decisiones),
       7→Uso del área recreativa y sendero interpretativo,
       8→Otro:,
       9→No estoy dispuesto a participar en ninguna."""
    if valor == 1:
        return "Jornadas de limpieza y saneamiento del arroyo"
    elif valor == 2:
        return "Reforestación de las márgenes"
    elif valor == 3:
        return "Recolección y separación de residuos sólidos"
    elif valor == 4:
        return "Capacitación y educación ambiental (talleres, diplomados)"
    elif valor == 5:
        return "Monitoreo comunitario de calidad del agua"
    elif valor == 6:
        return "Participación en el Consejo de Agua (toma de decisiones)"
    elif valor == 7:
        return "Uso del área recreativa y sendero interpretativo"
    elif valor == 8:
        return "Otro:"
    elif valor == 9:
        return "No estoy dispuesto a participar en ninguna"
    else:
        return str(valor)

ORDEN_P18 = [
    "Jornadas de limpieza y saneamiento del arroyo",
    "Reforestación de las márgenes",
    "Recolección y separación de residuos sólidos",
    "Capacitación y educación ambiental (talleres, diplomados)",
    "Monitoreo comunitario de calidad del agua",
    "Participación en el Consejo de Agua (toma de decisiones)",
    "Uso del área recreativa y sendero interpretativo",
    "Otro:",
    "No estoy dispuesto a participar en ninguna"
]

# --- Mapeo para P19 ---
def mapear_p19(valor):
    """Convierte 1→1–2 horas al mes, 2→3–4 horas al mes,
       3→5–8 horas al mes, 4→Más de 8 horas al mes,
       5→No estoy dispuesto a dedicar tiempo."""
    if valor == 1:
        return "1–2 horas al mes"
    elif valor == 2:
        return "3–4 horas al mes"
    elif valor == 3:
        return "5–8 horas al mes"
    elif valor == 4:
        return "Más de 8 horas al mes"
    elif valor == 5:
        return "No estoy dispuesto a dedicar tiempo"
    else:
        return str(valor)

ORDEN_P19 = [
    "1–2 horas al mes",
    "3–4 horas al mes",
    "5–8 horas al mes",
    "Más de 8 horas al mes",
    "No estoy dispuesto a dedicar tiempo"
]

# --- Mapeo para P20 ---
def mapear_p20(valor):
    """Convierte 1→Sí, estoy dispuesto a contribuir mensualmente,
       2→Sí, pero solo en ocasiones especiales,
       3→No, no estoy dispuesto a contribuir económicamente,
       4→No sabe / No opina."""
    if valor == 1:
        return "Sí, estoy dispuesto a contribuir mensualmente"
    elif valor == 2:
        return "Sí, pero solo en ocasiones especiales"
    elif valor == 3:
        return "No, no estoy dispuesto a contribuir económicamente"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P20 = [
    "Sí, estoy dispuesto a contribuir mensualmente",
    "Sí, pero solo en ocasiones especiales",
    "No, no estoy dispuesto a contribuir económicamente",
    "No sabe / No opina"
]

# --- Mapeo para P21 ---
def mapear_p21(valor):
    """Convierte 1→Sí, mucho, 2→Sí, pero poco,
       3→No, no confío, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, mucho"
    elif valor == 2:
        return "Sí, pero poco"
    elif valor == 3:
        return "No, no confío"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P21 = ["Sí, mucho", "Sí, pero poco", "No, no confío", "No sabe / No opina"]

# --- Mapeo para P22 ---
def mapear_p22(valor):
    """Convierte 1→Sí, mucho, 2→Sí, pero poco,
       3→No, no confío, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, mucho"
    elif valor == 2:
        return "Sí, pero poco"
    elif valor == 3:
        return "No, no confío"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P22 = ["Sí, mucho", "Sí, pero poco", "No, no confío", "No sabe / No opina"]

# --- Mapeo para P23 ---
def mapear_p23(valor):
    """Convierte 1→Sí, mucho, 2→Sí, pero poco,
       3→No, no confío, 4→No sabe / No opina."""
    if valor == 1:
        return "Sí, mucho"
    elif valor == 2:
        return "Sí, pero poco"
    elif valor == 3:
        return "No, no confío"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P23 = ["Sí, mucho", "Sí, pero poco", "No, no confío", "No sabe / No opina"]

# --- Mapeo para P24 ---
def mapear_p24(valor):
    """Convierte 1→Sí, la comunidad debe ser la principal protagonista,
       2→Sí, pero el gobierno debe liderar,
       3→No, el gobierno debe resolver sin la comunidad,
       4→No sabe / No opina."""
    if valor == 1:
        return "Sí, la comunidad debe ser la principal protagonista"
    elif valor == 2:
        return "Sí, pero el gobierno debe liderar"
    elif valor == 3:
        return "No, el gobierno debe resolver sin la comunidad"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P24 = [
    "Sí, la comunidad debe ser la principal protagonista",
    "Sí, pero el gobierno debe liderar",
    "No, el gobierno debe resolver sin la comunidad",
    "No sabe / No opina"
]

# --- Mapeo para P25 ---
def mapear_p25(valor):
    """Convierte 1→Sí, asistiría regularmente,
       2→Sí, pero solo ocasionalmente,
       3→No, no asistiría,
       4→No sabe / No opina."""
    if valor == 1:
        return "Sí, asistiría regularmente"
    elif valor == 2:
        return "Sí, pero solo ocasionalmente"
    elif valor == 3:
        return "No, no asistiría"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P25 = [
    "Sí, asistiría regularmente",
    "Sí, pero solo ocasionalmente",
    "No, no asistiría",
    "No sabe / No opina"
]

# --- Mapeo para P26 ---
def mapear_p26(valor):
    """Convierte 1→La comunidad y el gobierno resuelvan el problema del arroyo juntos, con participación activa de todos,
       2→El gobierno resuelva el problema sin necesidad de participación comunitaria,
       3→La comunidad resuelva el problema sola, sin apoyo del gobierno,
       4→No sabe / No opina."""
    if valor == 1:
        return "La comunidad y el gobierno resuelvan el problema del arroyo juntos, con participación activa de todos"
    elif valor == 2:
        return "El gobierno resuelva el problema sin necesidad de participación comunitaria"
    elif valor == 3:
        return "La comunidad resuelva el problema sola, sin apoyo del gobierno"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P26 = [
    "La comunidad y el gobierno resuelvan el problema del arroyo juntos, con participación activa de todos",
    "El gobierno resuelva el problema sin necesidad de participación comunitaria",
    "La comunidad resuelva el problema sola, sin apoyo del gobierno",
    "No sabe / No opina"
]

# --- Mapeo para P27 ---
def mapear_p27(valor):
    """Convierte 1→Estoy dispuesto a seguir conviviendo con el problema actual,
       2→No quiero seguir conviviendo, quiero que se resuelva,
       3→No tengo opinión clara."""
    if valor == 1:
        return "Estoy dispuesto a seguir conviviendo con el problema actual"
    elif valor == 2:
        return "No quiero seguir conviviendo, quiero que se resuelva"
    elif valor == 3:
        return "No tengo opinión clara"
    else:
        return str(valor)

ORDEN_P27 = [
    "Estoy dispuesto a seguir conviviendo con el problema actual",
    "No quiero seguir conviviendo, quiero que se resuelva",
    "No tengo opinión clara"
]


# --- Mapeo para P28 ---
def mapear_p28(valor):
    """Convierte 1→Sí, estoy muy dispuesto a apoyar la construcción del Polígono,
       2→Sí, estoy algo dispuesto,
       3→No, prefiero que otros lo resuelvan,
       4→No sabe / No opina."""
    if valor == 1:
        return "Sí, estoy muy dispuesto a apoyar la construcción del Polígono"
    elif valor == 2:
        return "Sí, estoy algo dispuesto"
    elif valor == 3:
        return "No, prefiero que otros lo resuelvan"
    elif valor == 4:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P28 = [
    "Sí, estoy muy dispuesto a apoyar la construcción del Polígono",
    "Sí, estoy algo dispuesto",
    "No, prefiero que otros lo resuelvan",
    "No sabe / No opina"
]

# --- Mapeo para P29 ---
def mapear_p29(valor):
    """Convierte 1→Mejora de la calidad del agua,
       2→Reducción de inundaciones,
       3→Recolección periódica de residuos sólidos,
       4→Educación ambiental para mis hijos,
       5→Área recreativa para la familia,
       6→Mejora de la biodiversidad (peces, aves, reptiles),
       7→Participación en decisiones sobre el arroyo,
       8→Otro."""
    if valor == 1:
        return "Mejora de la calidad del agua"
    elif valor == 2:
        return "Reducción de inundaciones"
    elif valor == 3:
        return "Recolección periódica de residuos sólidos"
    elif valor == 4:
        return "Educación ambiental para mis hijos"
    elif valor == 5:
        return "Área recreativa para la familia"
    elif valor == 6:
        return "Mejora de la biodiversidad (peces, aves, reptiles)"
    elif valor == 7:
        return "Participación en decisiones sobre el arroyo"
    elif valor == 8:
        return "Otro"
    else:
        return str(valor)

ORDEN_P29 = [
    "Mejora de la calidad del agua",
    "Reducción de inundaciones",
    "Recolección periódica de residuos sólidos",
    "Educación ambiental para mis hijos",
    "Área recreativa para la familia",
    "Mejora de la biodiversidad (peces, aves, reptiles)",
    "Participación en decisiones sobre el arroyo",
    "Otro"
]

# --- Mapeo para P30 ---
def mapear_p30(valor):
    """Convierte 1→Sí, definitivamente, 2→Sí, probablemente,
       3→No, probablemente no, 4→No, definitivamente no,
       5→No sabe / No opina."""
    if valor == 1:
        return "Sí, definitivamente"
    elif valor == 2:
        return "Sí, probablemente"
    elif valor == 3:
        return "No, probablemente no"
    elif valor == 4:
        return "No, definitivamente no"
    elif valor == 5:
        return "No sabe / No opina"
    else:
        return str(valor)

ORDEN_P30 = [
    "Sí, definitivamente",
    "Sí, probablemente",
    "No, probablemente no",
    "No, definitivamente no",
    "No sabe / No opina"
]


# Mapeo de nombres de propiedades a sus funciones y órdenes
MAPEO_PROPIEDADES = {
    "Sexo": {
        "mapear": mapear_sexo,
        "orden": ORDEN_SEXO
    },
    "Escolaridad": {
        "mapear": mapear_escolaridad,
        "orden": ORDEN_ESCOLARIDAD
    },
    "Tiempo de Residencia": {
        "mapear": mapear_tiempo_residencia,
        "orden": ORDEN_TIEMPO_RESIDENCIA
    },
    "Vive en ambas márgenes del arroyo?": {
        "mapear": mapear_vive_ambas_margenes,
        "orden": ORDEN_VIVE_AMBAS_MARGENES
    },
    "Afiliación a organizaciones de masas": {
        "mapear": mapear_afiliacion,
        "orden": ORDEN_AFILIACION
    },
    "P1": {
        "mapear": mapear_p1,
        "orden": ORDEN_P1
    },
    "P2": {
        "mapear": mapear_p2,
        "orden": ORDEN_P2
    },
    "P3": {
        "mapear": mapear_p3,
        "orden": ORDEN_P3
    },
    "P4": {
        "mapear": mapear_p4,
        "orden": ORDEN_P4
    },
    "P5": {
        "mapear": mapear_p5,
        "orden": ORDEN_P5
    },
    "P6": {
        "mapear": mapear_p6,
        "orden": ORDEN_P6
    },
    "P7": {
        "mapear": mapear_p7,
        "orden": ORDEN_P7
    },
    "P8": {
        "mapear": mapear_p8,
        "orden": ORDEN_P8
    },
    "P9": {
        "mapear": mapear_p9,
        "orden": ORDEN_P9
    },
    "P10": {
        "mapear": mapear_p10,
        "orden": ORDEN_P10
    },
    "P11": {
        "mapear": mapear_p11,
        "orden": ORDEN_P11
    },
    "P12": {
        "mapear": mapear_p12,
        "orden": ORDEN_P12
    },
    "P13": {
        "mapear": mapear_p13,
        "orden": ORDEN_P13
    },
    "P14": {
        "mapear": mapear_p14,
        "orden": ORDEN_P14
    },
    "P15": {
        "mapear": mapear_p15,
        "orden": ORDEN_P15
    },
    "P16": {
        "mapear": mapear_p16,
        "orden": ORDEN_P16
    },
    "P17": {
        "mapear": mapear_p17,
        "orden": ORDEN_P17
    },
    "P18": {
        "mapear": mapear_p18,
        "orden": ORDEN_P18
    },
    "P19": {
        "mapear": mapear_p19,
        "orden": ORDEN_P19
    },
    "P20": {
        "mapear": mapear_p20,
        "orden": ORDEN_P20
    },
    "P21": {
        "mapear": mapear_p21,
        "orden": ORDEN_P21
    },
    "P22": {
        "mapear": mapear_p22,
        "orden": ORDEN_P22
    },
    "P23": {
        "mapear": mapear_p23,
        "orden": ORDEN_P23
    },
    "P24": {
        "mapear": mapear_p24,
        "orden": ORDEN_P24
    },
    "P25": {
        "mapear": mapear_p25,
        "orden": ORDEN_P25
    },
    "P26": {
        "mapear": mapear_p26,
        "orden": ORDEN_P26
    },
    "P27": {
        "mapear": mapear_p27,
        "orden": ORDEN_P27
    },
    "P28": {
        "mapear": mapear_p28,
        "orden": ORDEN_P28
    },
    "P29": {
        "mapear": mapear_p29,
        "orden": ORDEN_P29
    },
    "P30": {
        "mapear": mapear_p30,
        "orden": ORDEN_P30
}
}

def limpiar_nombre(nombre):
    """Elimina caracteres no permitidos en nombres de archivo."""
    return re.sub(r'[^\w\-_]', '_', nombre)

def crear_directorio():
    """Crea la carpeta 'graficos' si no existe."""
    if not os.path.exists('graficos'):
        os.makedirs('graficos')

def guardar_grafico(nombre_propiedad, tipo, datos, estadisticas):
    """
    Genera y guarda un gráfico según el tipo de variable.
    """
    plt.figure(figsize=(12, 7))
    
    if tipo == 'numerica':
        datos_numeric = np.array(datos)
        plt.hist(datos_numeric, bins='auto', alpha=0.7, color='skyblue', edgecolor='black', density=True)
        try:
            from scipy.stats import gaussian_kde
            kde = gaussian_kde(datos_numeric)
            x_vals = np.linspace(datos_numeric.min(), datos_numeric.max(), 200)
            plt.plot(x_vals, kde(x_vals), 'r-', linewidth=2, label='Densidad')
            tiene_kde = True
        except ImportError:
            tiene_kde = False
            print("  (Nota: scipy no instalado, no se muestra curva de densidad)")
        
        plt.xlabel('Valor')
        plt.ylabel('Densidad')
        stats_text = (
            f"Media: {estadisticas['media']:.2f}\n"
            f"Mediana: {estadisticas['mediana']:.2f}\n"
            f"Desv. estándar: {estadisticas['std']:.2f}\n"
            f"Mín: {estadisticas['min']:.2f}  Máx: {estadisticas['max']:.2f}"
        )
        plt.annotate(stats_text, xy=(0.05, 0.85), xycoords='axes fraction',
                     bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
        if tiene_kde:
            plt.legend()
        plt.title(f'Distribución de {nombre_propiedad}')
    
    elif tipo == 'categorica':
        freq = estadisticas['frecuencias']
        if nombre_propiedad in MAPEO_PROPIEDADES:
            orden = MAPEO_PROPIEDADES[nombre_propiedad]["orden"]
            freq_ordenada = {cat: freq.get(cat, 0) for cat in orden if freq.get(cat, 0) > 0}
            categorias = list(freq_ordenada.keys())
            frecuencias = list(freq_ordenada.values())
        else:
            categorias = list(freq.keys())
            frecuencias = list(freq.values())
        
        plt.bar(categorias, frecuencias, color='lightgreen', edgecolor='black')
        plt.xlabel('Categoría')
        plt.ylabel('Frecuencia')
        total = sum(frecuencias)
        for i, (cat, freq_val) in enumerate(zip(categorias, frecuencias)):
            plt.text(i, freq_val + 0.3, f'{freq_val/total*100:.1f}%', ha='center', va='bottom')
        if 'moda' in estadisticas and estadisticas['moda'] is not None:
            plt.annotate(f"Moda: {estadisticas['moda']}", xy=(0.05, 0.95),
                         xycoords='axes fraction', bbox=dict(boxstyle="round", facecolor="white", alpha=0.8))
        plt.title(f'Distribución de {nombre_propiedad} (categórica)')
        plt.xticks(rotation=45, ha='right')
    
    elif tipo == 'multiple':
        freq = estadisticas['frecuencias']
        if nombre_propiedad in MAPEO_PROPIEDADES:
            orden = MAPEO_PROPIEDADES[nombre_propiedad]["orden"]
            opciones = [cat for cat in orden if cat in freq]
            frecuencias = [freq[cat] for cat in opciones]
        else:
            opciones = sorted(freq.keys())
            frecuencias = [freq[op] for op in opciones]
        
        plt.bar(opciones, frecuencias, color='lightcoral', edgecolor='black')
        plt.xlabel('Opción')
        plt.ylabel('Frecuencia')
        total = estadisticas['total_encuestados']
        for i, (op, freq_val) in enumerate(zip(opciones, frecuencias)):
            plt.text(i, freq_val + 0.3, f'{freq_val/total*100:.1f}%', ha='center', va='bottom')
        plt.annotate(f"Promedio opciones: {estadisticas['promedio_opciones']:.2f}",
                     xy=(0.05, 0.95), xycoords='axes fraction',
                     bbox=dict(boxstyle="round", facecolor="white", alpha=0.8))
        plt.title(f'Frecuencia de opciones en {nombre_propiedad}')
        plt.xticks(rotation=45, ha='right')
    
    nombre_archivo = f"graficos/{limpiar_nombre(nombre_propiedad)}.png"
    plt.tight_layout()
    plt.savefig(nombre_archivo, dpi=150)
    plt.close()
    print(f"  Gráfico guardado como: {nombre_archivo}")

def analizar_fila(nombre_propiedad, valores):
    """
    Analiza una fila del DataFrame (una propiedad) y muestra estadísticas
    según el tipo de dato (numérico, categórico o múltiple opción).
    Devuelve un diccionario con el análisis para graficar.
    """
    if any(',' in str(v) for v in valores):
        todas_opciones = []
        num_opciones_por_encuestado = []
        for v in valores:
            if pd.isna(v) or str(v).strip() == '':
                continue
            opciones = [int(x.strip()) for x in str(v).split(',') if x.strip() != '']
            todas_opciones.extend(opciones)
            num_opciones_por_encuestado.append(len(opciones))

        frecuencia = Counter(todas_opciones)
        total_encuestados = len(valores)
        promedio_opciones = np.mean(num_opciones_por_encuestado) if num_opciones_por_encuestado else 0

        if nombre_propiedad in MAPEO_PROPIEDADES:
            mapear_func = MAPEO_PROPIEDADES[nombre_propiedad]["mapear"]
            orden = MAPEO_PROPIEDADES[nombre_propiedad]["orden"]
            freq_mapeado = {}
            for k, v in frecuencia.items():
                label = mapear_func(k)
                freq_mapeado[label] = freq_mapeado.get(label, 0) + v
            freq_ordenado = {cat: freq_mapeado.get(cat, 0) for cat in orden if cat in freq_mapeado}
            frecuencia = freq_ordenado
        else:
            frecuencia = dict(frecuencia)

        print(f"\nPropiedad: {nombre_propiedad} (Múltiple opción)")
        print(f"  Número de encuestados: {total_encuestados}")
        print(f"  Promedio de opciones seleccionadas: {promedio_opciones:.2f}")
        print("  Frecuencia de cada opción:")
        for opcion, conteo in frecuencia.items():
            print(f"    {opcion}: {conteo} ({conteo / total_encuestados * 100:.1f}%)")
        
        return {
            'tipo': 'multiple',
            'nombre': nombre_propiedad,
            'estadisticas': {
                'frecuencias': dict(frecuencia),
                'total_encuestados': total_encuestados,
                'promedio_opciones': promedio_opciones
            }
        }

    valores_numericos = []
    for v in valores:
        try:
            valores_numericos.append(float(v))
        except (ValueError, TypeError):
            valores_numericos.append(None)

    if nombre_propiedad in MAPEO_PROPIEDADES:
        valores_limpios = []
        for v in valores_numericos:
            if v is not None:
                if v.is_integer():
                    valores_limpios.append(int(v))
                else:
                    valores_limpios.append(v)
        if not valores_limpios:
            valores_limpios = [v for v in valores if pd.notna(v) and str(v).strip() != '']
        freq = Counter(valores_limpios)
        total = len(valores_limpios)
        
        mapear_func = MAPEO_PROPIEDADES[nombre_propiedad]["mapear"]
        orden = MAPEO_PROPIEDADES[nombre_propiedad]["orden"]
        freq_mapeado = {}
        for k, v in freq.items():
            label = mapear_func(k)
            freq_mapeado[label] = freq_mapeado.get(label, 0) + v
        freq = {cat: freq_mapeado.get(cat, 0) for cat in orden if cat in freq_mapeado}
        moda_val = max(freq, key=freq.get) if freq else None

        print(f"\nPropiedad: {nombre_propiedad} (Categórica / Ordinal)")
        print(f"  Número de respuestas: {total}")
        print("  Frecuencias:")
        for cat, conteo in freq.items():
            print(f"    {cat}: {conteo} ({conteo / total * 100:.1f}%)")
        if moda_val is not None:
            print(f"  Moda: {moda_val} (frecuencia {freq[moda_val]})")
        
        return {
            'tipo': 'categorica',
            'nombre': nombre_propiedad,
            'datos': [],
            'estadisticas': {
                'frecuencias': dict(freq),
                'moda': moda_val
            }
        }

    if all(x is not None for x in valores_numericos):
        arr = np.array(valores_numericos)
        valores_unicos = set(arr)
        if len(valores_unicos) <= 6:
            if all(x.is_integer() for x in arr):
                freq = Counter(int(x) for x in arr)
            else:
                freq = Counter(arr)
            total = len(arr)
            moda_val = max(freq, key=freq.get) if freq else None

            print(f"\nPropiedad: {nombre_propiedad} (Categórica / Ordinal)")
            print(f"  Número de respuestas: {total}")
            print("  Frecuencias:")
            for cat, conteo in freq.items():
                print(f"    {cat}: {conteo} ({conteo / total * 100:.1f}%)")
            if moda_val is not None:
                print(f"  Moda: {moda_val} (frecuencia {freq[moda_val]})")
            
            return {
                'tipo': 'categorica',
                'nombre': nombre_propiedad,
                'datos': arr.tolist(),
                'estadisticas': {
                    'frecuencias': dict(freq),
                    'moda': moda_val
                }
            }
        else:
            media = np.mean(arr)
            mediana = np.median(arr)
            std = np.std(arr)
            minimo = np.min(arr)
            maximo = np.max(arr)
            q25 = np.percentile(arr, 25)
            q75 = np.percentile(arr, 75)
            print(f"\nPropiedad: {nombre_propiedad} (Numérica)")
            print(f"  Número de respuestas: {len(arr)}")
            print(f"  Media: {media:.2f}")
            print(f"  Mediana: {mediana:.2f}")
            print(f"  Desviación estándar: {std:.2f}")
            print(f"  Mínimo: {minimo:.2f}")
            print(f"  Máximo: {maximo:.2f}")
            print(f"  Cuartil 25%: {q25:.2f}")
            print(f"  Cuartil 75%: {q75:.2f}")
            
            return {
                'tipo': 'numerica',
                'nombre': nombre_propiedad,
                'datos': arr.tolist(),
                'estadisticas': {
                    'media': media,
                    'mediana': mediana,
                    'std': std,
                    'min': minimo,
                    'max': maximo,
                    'q25': q25,
                    'q75': q75
                }
            }
    else:
        valores_validos = [v for v in valores if pd.notna(v) and str(v).strip() != '']
        freq = Counter(valores_validos)
        total = len(valores_validos)
        moda_val = max(freq, key=freq.get) if freq else None

        print(f"\nPropiedad: {nombre_propiedad} (Categórica)")
        print(f"  Número de respuestas válidas: {total}")
        print("  Frecuencias:")
        for cat, conteo in freq.items():
            print(f"    {cat}: {conteo} ({conteo / total * 100:.1f}%)")
        if moda_val is not None:
            print(f"  Moda: {moda_val} (frecuencia {freq[moda_val]})")
        
        return {
            'tipo': 'categorica',
            'nombre': nombre_propiedad,
            'datos': valores_validos,
            'estadisticas': {
                'frecuencias': dict(freq),
                'moda': moda_val
            }
        }

def main():
    crear_directorio()
    try:
        df = pd.read_csv('datos.csv', header=None, dtype=str)
    except FileNotFoundError:
        print("Error: No se encontró el archivo 'datos.csv'.")
        return

    df.set_index(0, inplace=True)

    for nombre_propiedad, fila in df.iterrows():
        valores = fila.tolist()
        analisis = analizar_fila(nombre_propiedad, valores)
        if analisis is not None:
            guardar_grafico(analisis['nombre'], analisis['tipo'],
                            analisis.get('datos', []), analisis['estadisticas'])

if __name__ == "__main__":
    main()
