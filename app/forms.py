from flask_wtf import FlaskForm
from wtforms import SelectField, IntegerField, BooleanField, SubmitField
from wtforms.validators import Optional, NumberRange


class Base(FlaskForm):
    class Meta:
        csrf = False


class F_ExploradorDestinos(Base):
    entorno = SelectField(
        "Entorno",
        choices=[
            ("", "Cualquiera"),
            ("Playa", "Playa"),
            ("Montaña", "Montaña"),
            ("Ciudad", "Ciudad"),
        ],
    )
    sinVisado = BooleanField("Solo destinos sin visado")
    buscar = SubmitField("Buscar")


class F_ComparadorAlojamientos(Base):
    presupuestoMax = IntegerField(
        "Presupuesto maximo por noche (€)",
        validators=[
            Optional(),
            NumberRange(
                min=1, max=2000, message="Introduzca un precio entre 1 y 2000 €"
            ),
        ],
    )
    tipo = SelectField(
        "Tipo",
        choices=[
            ("", "Cualquiera"),
            ("Hotel", "Hotel"),
            ("Hostal", "Hostal"),
            ("Cabaña", "Cabaña"),
        ],
    )
    desayuno = BooleanField("Desayuno incluido")
    mascotas = BooleanField("Admite mascotas")
    buscar = SubmitField("Buscar")


class F_Asistente(Base):
    entorno = F_ExploradorDestinos.entorno
    sinVisado = F_ExploradorDestinos.sinVisado
    tipo = F_ComparadorAlojamientos.tipo
    presupuestoMax = F_ComparadorAlojamientos.presupuestoMax
    desayuno = F_ComparadorAlojamientos.desayuno
    buscar = SubmitField("Buscar")
