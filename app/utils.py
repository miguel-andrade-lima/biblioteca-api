from flask import jsonify, request


def resposta(
    dados=None,
    mensagem="Sucesso",
    status=200
):

    corpo = {
        "mensagem": mensagem
    }

    if dados is not None:
        corpo["dados"] = dados

    return jsonify(corpo), status


def obter_json():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return None

    return dados