from flask import Blueprint, render_template, request, redirect, url_for

bp = Blueprint("options", __name__, url_prefix="/options")
_positions_mem = []  # MOCK em memória

# ---- SEED INICIAL: posições já preenchidas ----
seed_positions = [
    {"ativo":"BBAST190W4","qtde":100,"exposicao":"1.908,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,65","premio_liq":"0,60","strike":"19,08","data_compra":"2025-08-13","mes":"8","vencimento":"2025-08-22","total":"59,97","pct":"3,14","carteira":"PÓ"},
    {"ativo":"BBAST190W5","qtde":100,"exposicao":"1.900,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,11","premio_liq":"0,11","strike":"19,00","data_compra":"2025-08-20","mes":"8","vencimento":"2025-08-29","total":"11,03","pct":"0,58","carteira":"PÓ"},
    {"ativo":"BBAST195W5","qtde":100,"exposicao":"1.900,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,05","premio_liq":"0,17","strike":"19,00","data_compra":"2025-08-22","mes":"8","vencimento":"2025-08-22","total":"17,03","pct":"0,90","carteira":"PÓ"},
    {"ativo":"BBASU185W1","qtde":100,"exposicao":"1.850,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,17","premio_liq":"0,17","strike":"18,50","data_compra":"2025-08-21","mes":"8","vencimento":"2025-09-05","total":"17,03","pct":"0,92","carteira":"PÓ"},
    {"ativo":"BBASU190W1","qtde":100,"exposicao":"1.900,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,60","premio_liq":"0,63","strike":"19,00","data_compra":"2025-08-14","mes":"8","vencimento":"2025-09-05","total":"62,97","pct":"3,31","carteira":"PÓ"},
    {"ativo":"BBASU205","qtde":200,"exposicao":"4.036,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,51","premio_liq":"0,48","strike":"20,18","data_compra":"2025-08-25","mes":"8","vencimento":"2025-09-19","total":"96,92","pct":"2,40","carteira":""},
    {"ativo":"BBSEU361","qtde":200,"exposicao":"6.372,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,35","premio_liq":"0,18","strike":"31,86","data_compra":"2025-08-15","mes":"8","vencimento":"2025-09-19","total":"35,00","pct":"0,55","carteira":""},
    {"ativo":"CMIGV115","qtde":300,"exposicao":"3.225,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,16","premio_liq":"0,16","strike":"10,75","data_compra":"2025-08-26","mes":"8","vencimento":"2025-10-17","total":"48,00","pct":"1,49","carteira":""},
    {"ativo":"CMIGV123","qtde":500,"exposicao":"5.750,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,45","premio_liq":"0,44","strike":"11,50","data_compra":"2025-08-29","mes":"8","vencimento":"2025-10-17","total":"220,30","pct":"3,83","carteira":""},
    {"ativo":"CMIGW116","qtde":400,"exposicao":"4.332,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,25","premio_liq":"0,25","strike":"10,83","data_compra":"2025-09-01","mes":"9","vencimento":"2025-11-21","total":"100,00","pct":"2,31","carteira":""},
    {"ativo":"CXSEU147","qtde":300,"exposicao":"4.236,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,16","premio_liq":"0,14","strike":"14,12","data_compra":"2025-09-02","mes":"9","vencimento":"2025-09-19","total":"42,97","pct":"1,01","carteira":""},
    {"ativo":"CXSEV146","qtde":300,"exposicao":"4.209,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,16","premio_liq":"0,14","strike":"14,03","data_compra":"2025-09-02","mes":"9","vencimento":"2025-10-17","total":"42,97","pct":"1,02","carteira":""},
    {"ativo":"KLBNV182","qtde":500,"exposicao":"8.990,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,23","premio_liq":"0,21","strike":"17,98","data_compra":"2025-09-01","mes":"9","vencimento":"2025-10-17","total":"103,81","pct":"1,15","carteira":""},
    {"ativo":"CMIGW114","qtde":500,"exposicao":"5.290,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,22","premio_liq":"0,21","strike":"10,58","data_compra":"2025-09-03","mes":"9","vencimento":"2025-11-21","total":"104,90","pct":"1,98","carteira":""},
    {"ativo":"CMIGI116","qtde":500,"exposicao":"5.415,00","ordem1":"VENDA","ordem2":"CALL","premio":"0,31","premio_liq":"0,31","strike":"10,83","data_compra":"2025-09-09","mes":"9","vencimento":"2025-09-19","total":"155,00","pct":"2,86","carteira":"ENCERRADA"},
    {"ativo":"CMIGI116","qtde":500,"exposicao":"5.415,00","ordem1":"VENDA","ordem2":"CALL","premio":"0,29","premio_liq":"0,29","strike":"10,83","data_compra":"2025-09-09","mes":"9","vencimento":"2025-09-19","total":"145,00","pct":"2,68","carteira":"ENCERRADA"},
    {"ativo":"CMIGI116","qtde":100,"exposicao":"1.083,00","ordem1":"COMPRA","ordem2":"CALL","premio":"-0,33","premio_liq":"-0,33","strike":"10,83","data_compra":"2025-09-09","mes":"9","vencimento":"2025-09-19","total":"-33,00","pct":"-3,05","carteira":"ENCERRADA"},
    {"ativo":"CMIGI116","qtde":900,"exposicao":"9.747,00","ordem1":"COMPRA","ordem2":"CALL","premio":"-0,32","premio_liq":"-0,32","strike":"10,83","data_compra":"2025-09-09","mes":"9","vencimento":"2025-09-19","total":"-288,00","pct":"-2,95","carteira":"ENCERRADA"},
    {"ativo":"CMIGV118","qtde":500,"exposicao":"5.500,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,21","premio_liq":"0,16","strike":"11,00","data_compra":"2025-09-09","mes":"9","vencimento":"2025-10-17","total":"81,20","pct":"1,48","carteira":""},
    {"ativo":"CXSEV149","qtde":500,"exposicao":"7.140,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,21","premio_liq":"0,20","strike":"14,28","data_compra":"2025-09-11","mes":"9","vencimento":"2025-10-17","total":"100,47","pct":"1,41","carteira":""},
    {"ativo":"CXSEV146","qtde":300,"exposicao":"4.209,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,18","premio_liq":"0,17","strike":"14,03","data_compra":"2025-09-11","mes":"9","vencimento":"2025-10-17","total":"51,00","pct":"1,21","carteira":""},
    {"ativo":"CXSEV146","qtde":300,"exposicao":"4.209,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,19","premio_liq":"0,18","strike":"14,03","data_compra":"2025-09-12","mes":"9","vencimento":"2025-10-17","total":"54,00","pct":"1,28","carteira":""},
    {"ativo":"BBSEX320","qtde":400,"exposicao":"12.804,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,73","premio_liq":"0,73","strike":"32,01","data_compra":"2025-09-15","mes":"9","vencimento":"2025-12-19","total":"292,00","pct":"2,28","carteira":""},
    {"ativo":"BBSEW332","qtde":400,"exposicao":"12.504,00","ordem1":"VENDA","ordem2":"PUT","premio":"0,46","premio_liq":"0,46","strike":"31,26","data_compra":"2025-09-15","mes":"9","vencimento":"2025-11-21","total":"184,00","pct":"1,47","carteira":""},
]

# Usaremos uma lista em memória para exibir no template
_positions_mem = seed_positions.copy()


@bp.get("/positions")
def list_positions():
    # mostra os dados (seed + o que for salvo via modal)
    return render_template("options/positions.html", positions=_positions_mem)

@bp.post("/positions")
def create_position():
    from flask import request, redirect, url_for
    f = request.form
    novo = {
        "ativo": f.get("ativo"),
        "qtde": int(f.get("qtde") or 0),
        "exposicao": f.get("exposicao") or "0,00",
        "ordem1": f.get("ordem1"),
        "ordem2": f.get("ordem2"),
        "premio": f.get("premio") or "0,00",
        "premio_liq": f.get("premio_liq") or "0,00",
        "strike": f.get("strike") or "0,00",
        "data_compra": f.get("data_compra"),   # usei ISO yyyy-mm-dd
        "mes": f.get("mes"),
        "vencimento": f.get("vencimento"),
        "total": f.get("total") or "0,00",
        "pct": f.get("pct") or "0,00",
        "carteira": f.get("carteira") or "",
    }
    _positions_mem.append(novo)
    return redirect(url_for("options.list_positions"))

