from data.data_destinos import DestinosTuristicos as data_Destinos
from data.data_alojamientos import AlojamientosTuristicos as data_Alojamientos
from data.data_actividades import ActividadesTuristicas as data_Actividades


##          #######################################################################################################################
#                                                              FUNCIONES
##          #######################################################################################################################


# ----------------------------------------------------------------------------------------------------------------------------------
#    Bloque 1: Existe?                              (FICHAS DETALLADAS DE LAS LISTAS)
# ----------------------------------------------------------------------------------------------------------------------------------
# Le pasamos el atributo [id]
def buscar_destino(id):
    # Recorre la Base de Datos Destinos (values = valores)
    for lista_destinos in data_Destinos.values():
        # Recorre el Diccionario de Cada Pais (el [id] esta dentro del diccionario de cada pais)
        for destino in lista_destinos:
            # Si el [id] del Diccionario coincide con el que le pasamos:
            if destino["id"] == id:
                # Nos devuelve el DESTINO (value -> [obj.Diccionario])
                return destino

    # Sigue recorriendo la Base de Datos
    # Al terminar si no coincide con ninguna devuelve [None]
    return None


# Le pasamos el atributo [id]
def buscar_alojamiento(id):
    # Recorre la Base de Datos Alojamientos (items = clave : valor)
    for pais, ciudades in data_Alojamientos.items():
        # Recorre la lista de Alojamientos de cada Ciudad
        for ciudad, lista in ciudades.items():
            # Recorre el Diccionario de cada Alojamiento
            for item in lista:
                # Si el [id] del Diccionario coincide con el que le pasamos:
                if item["id"] == id:
                    # Nos devuelve el ALOJAMIENTO ( value -> [obj.Diccionario])
                    return item

    # Sigue recorriendo la Base de Datos
    # Al terminar si no coincide con ninguna devuelve [None]
    return None


# Le pasamos el atributo [id]
def buscar_actividad(id):
    # Recorre la Base de Datos Actividades (values = valor)
    for ciudades in data_Actividades.values():
        # Recorre las Ciudades de cada Pais
        for lista in ciudades.values():
            # Recorre el Diccionario de cada Ciudad
            for actividad in lista:
                # Si el [id] del Diccionario coincide con el que le pasamos:
                if actividad["id"] == id:
                    # Nos devuelve la ACTIVIDAD ( value -> [obj.Diccionario])
                    return actividad

    # Sigue recorriendo la Base de Datos
    # Al terminar si no coincide con ninguna devuelve [None]
    return None


# ------------------------------------------------
#     Bloque 1.1: Dame el Pais u Destino?
# ------------------------------------------------
# Le pasamos el atributo [id]
# Lo mismo q (buscar_destino()) pero esta vez al pasar items(clave : valor) nos quedamos con  el PAIS (clave) -> key
def pais_de_destino(id):
    for pais, lista_destinos in data_Destinos.items():
        for destino in lista_destinos:
            if destino["id"] == id:
                return pais

    # Sigue recorriendo la Base de Datos
    # Al terminar si no coincide con ninguna devuelve [None]
    return None


# Le pasamos el atributo [id]
def destino_de_alojamiento(id):
    for pais, ciudades in data_Alojamientos.items():
        for ciudad, lista in ciudades.items():
            for item in lista:
                if item["id"] == id:
                    # Ya sabemos el pais y la ciudad del alojamiento.
                    # Ahora abrimos la lista de Destinos de ESE pais
                    # (.get devuelve una lista vacia si el pais no existe)
                    for d in data_Destinos.get(pais, []):
                        # Buscamos el Destino cuyo nombre es igual al de la ciudad
                        if d["Destino"] == ciudad:
                            # Devuelve el DESTINO (el Diccionario completo)
                            return d

    # Sigue recorriendo la Base de Datos
    # Al terminar si no coincide con ninguna devuelve [None]
    return None


# Le pasamos el atributo [id]
def destino_de_actividad(id):
    for pais, ciudades in data_Actividades.items():
        for ciudad, lista in ciudades.items():
            for actividad in lista:
                if actividad["id"] == id:
                    for destino in data_Destinos.get(pais, []):
                        if destino["Destino"] == ciudad:
                            return destino
    return None


# ------------------------------------------------------------------------------------------------------------------------------------------------------
#    Bloque 2: Que hay en un Destino?                                     (FICHA DESTINO)
# -------------------------------------------------------------------------------------------------------------------------------------------------------


# Dame Los Alojamientos ej: (la lista de alojamiendos de (japon, kioto))
def alojamientos_de_destino(pais, nombre_destino):
    # .get(clave, valor_por_defecto) busca una clave y, si no existe, devuelve
    # el valor por defecto. Asi, un destino sin alojamientos (Zanzibar) devuelve
    # una lista vacia [] en vez de dar error.
    return data_Alojamientos.get(pais, {}).get(nombre_destino, [])


# Dame las actividades ej: (la lista de actividades de (japon, kioto))
def actividades_de_destino(pais, nombre_destino):
    return data_Actividades.get(pais, {}).get(nombre_destino, [])


# ------------------------------------------------------------------------------------------------------------------------------------------------------
#    Bloque 3: Filtros                                            (BUSCADORES PARA MENU CABECERA)
# -------------------------------------------------------------------------------------------------------------------------------------------------------


# Comparador de Alojamientos // Requisitos:
def filtrar_alojamientos(presupuesto_max, tipo, desayuno, mascotas):
    resultados = []
    # Recorremos la Base de Datos Alojamientos
    for ciudades in data_Alojamientos.values():
        # Recorremos las Ciudades
        for lista in ciudades.values():
            # Recorremos los Diccionarios
            for item in lista:
                # Si ponemos un presupuesto y este es menor al del alojamiento (no va)
                if presupuesto_max and item["Precio"] > presupuesto_max:
                    continue
                # Si ponemos un tipo y este no coincide (no va)
                if tipo and item["Tipo"] != tipo:
                    continue
                # Si marcamos y este no tiene (no va)
                if desayuno and not item["Desayuno"]:
                    continue
                # Si marcamos y este no tiene (no va)
                if mascotas and not item["AdmiteMascotas"]:
                    continue
                # Despues de filtrar la busqueda nos quedamos con las coincidencias
                resultados.append(item)
    return resultados


# Explorar Destinos // Requisitos:
def filtrar_destinos(entorno, sin_visado):
    resultados = []
    for lista_destinos in data_Destinos.values():
        for item in lista_destinos:
            if entorno and item["Entorno"] != entorno:
                continue
            if sin_visado and item["VisadoRequerido"]:
                continue
            # Igual q el anterior luego del filtrado nos quedamos con las coincidencias
            resultados.append(item)
    return resultados


# ASISTENTE   // Requisitos:
def filtrar_asistente(entorno, sin_visado, tipo, presupuesto_max, desayuno):
    resultados = []

    for pais, lista_destinos in data_Destinos.items():
        for destino in lista_destinos:
            # Filtro Primero Los DESTINOS---------------------------------------
            if entorno and destino["Entorno"] != entorno:
                continue
            if sin_visado and destino["VisadoRequerido"]:
                continue

            # Alojamientos del Destino (si no tiene, lista vacia)---------------[funcion de bloque 2]
            alojamientos = alojamientos_de_destino(pais, destino["Destino"])

            for alojamiento in alojamientos:
                # Filtro de los ALOJAMIENTOS------------------------------------
                if presupuesto_max and alojamiento["Precio"] > presupuesto_max:
                    continue
                if tipo and alojamiento["Tipo"] != tipo:
                    continue
                if desayuno and not alojamiento["Desayuno"]:
                    continue

                # Guardamos a los Campeones Sobrevivientes
                resultados.append({"destino": destino, "alojamiento": alojamiento})

    return resultados


# ------------------------------------------------------------------------------------------------------------------------------------------------------
#    Bloque 4: listas preparadas                                     (LISTAS PREPARADAS)
# -------------------------------------------------------------------------------------------------------------------------------------------------------
def destinos_por_pais():
    grupos = []
    for pais, lista in data_Destinos.items():
        grupos.append({"pais": pais, "destinos": lista})
    return grupos


def alojamientos_por_ciudad():
    grupos = []
    for ciudades in data_Alojamientos.values():
        for ciudad, lista in ciudades.items():
            grupos.append({"ciudad": ciudad, "alojamientos": lista})
    return grupos


def actividades_por_ciudad():
    grupos = []
    for ciudades in data_Actividades.values():
        for ciudad, lista in ciudades.items():
            grupos.append({"ciudad": ciudad, "actividades": lista})
    return grupos
