from flask import Blueprint, render_template, request, redirect, url_for, flash
from ..services.partido_service import PartidoService
from ..services.prediccion_service import PrediccionService

main_bp = Blueprint("main", __name__)

partido_service = PartidoService()
pred_service = PrediccionService()


@main_bp.route("/")
def index():
    partidos = partido_service.list_partidos()
    return render_template("index.html", partidos=partidos)


@main_bp.route("/predicciones")
def predicciones():
    preds = pred_service.list_predicciones()
    return render_template("predicciones.html", predicciones=preds)


@main_bp.route("/prediccion/new/<int:partido_id>", methods=["GET", "POST"])
def new_prediccion(partido_id):

    partido = partido_service.get_partido(partido_id)

    if not partido:
        flash("Partido no encontrado", "danger")
        return redirect(url_for("main.index"))

    if request.method == "POST":
        ganador = request.form.get("ganador")
        goles_local = int(request.form.get("goles_local", 0))
        goles_visitante = int(request.form.get("goles_visitante", 0))

        try:
            pred_service.register(
                partido_id,
                ganador,
                goles_local,
                goles_visitante
            )

            flash("Predicción registrada", "success")
            return redirect(url_for("main.predicciones"))

        except Exception as e:
            flash(str(e), "danger")

    return render_template(
        "new_prediction.html",
        partido=partido
    )