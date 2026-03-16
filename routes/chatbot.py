from flask import request, jsonify
from app import app
from services.ai_chatbot import asistente_virtual


@app.route("/chatbot", methods=["POST"])
def chatbot():

    data = request.get_json()

    pregunta = data.get("mensaje")

    respuesta = asistente_virtual(pregunta)

    return jsonify({"respuesta": respuesta})


#@app.route("/chatbot", methods=["POST"])
#def chatbot():

    #return jsonify({"respuesta": "Chatbot funcionando"})