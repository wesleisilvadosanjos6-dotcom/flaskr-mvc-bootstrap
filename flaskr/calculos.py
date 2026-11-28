from flask import Blueprint, render_template, request, flash

bp = Blueprint("calculos", __name__, url_prefix="/calculos")


def calcular_irpf(salario_bruto: float) -> float:
    """Cálculo simplificado de IRPF mensal com base na tabela 2026.
    Não aplica deduções de INSS nem a redução especial da Lei 15.270/2025
    para manter a lógica didática e direta.
    """
    if salario_bruto <= 2428.80:
        return 0.0
    elif salario_bruto <= 2826.65:
        return (salario_bruto * 0.075) - 182.16
    elif salario_bruto <= 3751.05:
        return (salario_bruto * 0.15) - 394.16
    elif salario_bruto <= 4664.68:
        return (salario_bruto * 0.225) - 675.49
    else:
        return (salario_bruto * 0.275) - 908.73


def calcular_decimo_terceiro(salario_base: float, meses: int) -> float:
    """Valor proporcional aproximado do 13º salário.
    Fórmula clássica: (salário / 12) * meses trabalhados.
    """
    if meses < 0:
        meses = 0
    if meses > 12:
        meses = 12
    return (salario_base / 12.0) * meses


@bp.route("/painel", methods=("GET", "POST"))
def painel():
    resultado_irpf = None
    resultado_decimo = None

    if request.method == "POST":
        tipo = request.form.get("tipo")

        if tipo == "irpf":
            try:
                salario = float(request.form.get("salario_bruto", 0).replace(",", "."))
                if salario < 0:
                    flash("Salário não pode ser negativo.")
                else:
                    resultado_irpf = round(calcular_irpf(salario), 2)
            except ValueError:
                flash("Valor de salário inválido para o IRPF.")

        elif tipo == "decimo":
            try:
                salario = float(request.form.get("salario_base", 0).replace(",", "."))
                meses = int(request.form.get("meses", 0))
                if salario < 0:
                    flash("Salário base não pode ser negativo.")
                else:
                    resultado_decimo = round(calcular_decimo_terceiro(salario, meses), 2)
            except (ValueError, TypeError):
                flash("Valores inválidos para o cálculo de rescisão.")

    return render_template(
        "calculos/index.html",
        resultado_irpf=resultado_irpf,
        resultado_decimo=resultado_decimo
    )
