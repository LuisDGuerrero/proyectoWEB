from flask import Flask, render_template, request, url_for, redirect, abort
from data.data_destinos import DestinosTuristicos as data_Destinos
from data.data_actividades import ActividadesTuristicas as data_Actividades
from data.data_alojamientos import AlojamientosTuristicos as data_Alojamientos
from forms import F_ExploradorDestinos
from forms import F_ComparadorAlojamientos
from forms import F_Asistente
from funciones import (
    buscar_destino,
    pais_de_destino,
    buscar_alojamiento,
    destino_de_alojamiento,
    buscar_actividad,
    destino_de_actividad,
    alojamientos_de_destino,
    actividades_de_destino,
    filtrar_alojamientos,
    filtrar_destinos,
    filtrar_asistente,
    destinos_por_pais,
    alojamientos_por_ciudad,
    actividades_por_ciudad,
)


# Inicializamos la aplicación
app = Flask(__name__)


##          #######################################################################################################################
#                                                              RUTAS
##          #######################################################################################################################
# <------------------------------------------------- Ruta 1: Pagina Principal (Home) -------------------------------------------------------->
@app.route("/")
def F_home():
    # Sumo el total de Destinos (sumando las Ciudades x cada Pais)
    totalDestinos = sum(
        len(lista_destinos) for lista_destinos in data_Destinos.values()
    )

    # Sumo el total de Alojamientos (sumando los Alojamientos x cada Ciudad x cada Pais)
    totalAlojamientos = sum(
        len(alojamientos_ciudad)
        for pais in data_Alojamientos.values()
        for alojamientos_ciudad in pais.values()
    )

    # Sumo el total de Actividades (sumando las Actividades x cada Ciudad x cada Pais)
    totalActividades = sum(
        len(actividades_ciudad)
        for pais in data_Actividades.values()
        for actividades_ciudad in pais.values()
    )

    # Lee la Pagina Web y permite a la pagina leer los datos de Python
    return render_template(
        "H_base.html",
        destinos=totalDestinos,
        alojamientos=totalAlojamientos,
        actividades=totalActividades,
    )


# <----------------------------------------- Ruta 2: Pagina de informacion de la empresa (OurInfo) ----------------------------------------->
@app.route("/SobreNosotros")
def F_ourInfo():
    return render_template("H_aboutUs.html")


# <------------------------------------------ Ruta 3: Pagina para Listar los Destinos (Destinys) ------------------------------------------->
@app.route("/Destinos")
def F_destinys():
    return render_template("H_destinyList.html", grupos=destinos_por_pais())


# <-------------------------------- Ruta 4: Pagina para Filtrar el [id] de los Destinos (DestinyDetails) ------------------------------------>
@app.route("/Destino/<int:id>")
def F_destinyDetails(id):
    destino = buscar_destino(id)
    if not destino:
        abort(404)
    pais = pais_de_destino(id)
    alojamientos = alojamientos_de_destino(pais, destino["Destino"])
    actividades = actividades_de_destino(pais, destino["Destino"])

    return render_template(
        "H_destinyDetails.html",
        destino=destino,
        pais=pais,
        alojamientos=alojamientos,
        actividades=actividades,
    )


# <----------------------------------------- Ruta 5: Pagina para Listar los Alojamientos (Hoteles) ------------------------------------------>
@app.route("/Alojamientos")
def F_hotels():
    return render_template("H_alojamientoList.html", grupos=alojamientos_por_ciudad())


# <-------------------------------- Ruta 6: Pagina para Filtrar los [id] de los Alojamientos (HotelesDetails) ------------------------------------>
@app.route("/Alojamiento/<string:id>")
def F_hotelsDetails(id):
    alojamiento = buscar_alojamiento(id)
    if not alojamiento:
        abort(404)
    destino = destino_de_alojamiento(id)

    return render_template(
        "H_alojamientoDetails.html", alojamiento=alojamiento, destino=destino
    )


# <--------------------------------------------- Ruta 7: Pagina para Listar las Actividades (Activitys) ------------------------------------------>
@app.route("/Actividades")
def F_activitys():
    return render_template("H_activityList.html", grupos=actividades_por_ciudad())


# <-------------------------------- Ruta 8: Pagina para Filtrar los [id] de las Actividades (ActivitysDetails) ------------------------------------>
@app.route("/Actividades/<string:id>")
def F_activityDetails(id):
    actividad = buscar_actividad(id)
    if not actividad:
        abort(404)
    destino = destino_de_actividad(id)

    return render_template(
        "H_activityDetails.html", actividad=actividad, destino=destino
    )


##          #######################################################################################################################
#                                                              RUTAS MENU CABECERA
##          #######################################################################################################################


# <----------------------------------------------- Ruta 9: Comparador de Alojamientos (comparador) ------------------------------------------------>
@app.route("/ComparadorAlojamientos", methods=["GET", "POST"])
def F_comparador():
    form = F_ComparadorAlojamientos()
    resultados = None
    if form.validate_on_submit():
        resultados = filtrar_alojamientos(
            form.presupuestoMax.data,
            form.tipo.data,
            form.desayuno.data,
            form.mascotas.data,
        )

    return render_template("B_Alojamientos.html", form=form, resultados=resultados)


# <----------------------------------------------- Ruta 10: Explorador de Destinos (explorador) ------------------------------------------------>
@app.route("/ExploradorDestinos", methods=["GET", "POST"])
def F_explorador():
    form = F_ExploradorDestinos()
    resultados = None
    if form.validate_on_submit():
        resultados = filtrar_destinos(form.entorno.data, form.sinVisado.data)

    return render_template("B_Destinos.html", form=form, resultados=resultados)


# <----------------------------------------------- Ruta 11: Asistente Principal (asistente) ------------------------------------------------>
@app.route("/Asistente", methods=["GET", "POST"])
def F_asistente():
    form = F_Asistente()
    resultados = None
    if form.validate_on_submit():
        resultados = filtrar_asistente(
            form.entorno.data,
            form.sinVisado.data,
            form.tipo.data,
            form.presupuestoMax.data,
            form.desayuno.data,
        )

    return render_template("Asistente.html", form=form, resultados=resultados)


# <-------------------------------- Error 404: Pagina no encontrada ------------------------------------>
@app.errorhandler(404)
def F_notFound(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    # host='0.0.0.0' es VITAL en Docker para que el servidor sea accesible desde fuera del contenedor
    # debug=True hará que el servidor se reinicie automáticamente si cambias este archivo
    app.run(host="0.0.0.0", port=5000, debug=True)
