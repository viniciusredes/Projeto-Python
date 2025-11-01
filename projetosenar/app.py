from flask import Flask, jsonify, request
import datetime

app = Flask(__name__)

@app.route('/', methods=['GET'])
def hello_api():
  return jsonify({"mensagem":"API de Monitoramento da Lavoura online"})

leituras_lavoura = [
  {"id":1,"id_talhao":"T01","sensor":"Umidade","valor":65.5},{"id":2,"id_talhao":"T01","sensor":"Temperatura","valor":28.2},
  {"id":3,"id_talhao":"T02","sensor":"Umidade","valor":58.0},
  {"id":4,"id_talhao":"T02","sensor":"Temperatura","valor":34.0}
  ]

@app.route('/monitoramento/leituras',methods=['GET'])
def get_todas_leituras():
  return jsonify(leituras_lavoura)

@app.route('/monitoramento/talhoes/<string:id_talhao>/leituras', methods=['GET'])
def get_leituras_por_talhao(id_talhao):
  leituras_do_talhao = [
    leitura for leitura in leituras_lavoura
    if leitura["id_talhao"] == id_talhao]
  if not leituras_do_talhao:
    return jsonify({"erro": "Nenhuma leitura encontrada para este talhão"}), 404
  return jsonify(leituras_do_talhao)

@app.route('/monitoramento/sensores/<int:id>/leituras', methods=['GET'])
def get_leituras_por_sensor(id):
  leituras_do_sensor = [
    leitura for leitura in leituras_lavoura
    if leitura["id"] == id
  ]
  return jsonify(leituras_do_sensor)

@app.route('/monitoramento/leituras', methods=['POST'])
def registrar_nova_leitura():
  dados_leitura = request.get_json()

  nova_leitura = {
    "id": len(leituras_lavoura) + 1,
    "id_talhao":dados_leitura['id_talhao'],
    "sensor": dados_leitura['sensor'],
    "valor": dados_leitura['valor'],
    "timestamp": datetime.datetime.now().isoformat()
  }
  
  leituras_lavoura.append(nova_leitura)

  return jsonify({
      "mensagem": "Leitura registrada com sucesso!", 
      "leitura": nova_leitura
  }),201

@app.errorhandler(404)
def not_found(error):
  return jsonify({"erro":"Recurso não encontrado"}),404

@app.errorhandler(500)
def internal_error(error):
  return jsonify({"erro":"Ocorreu um erro interno no servidor"}),500


if __name__ == '__main__':
  app.run(host='0.0.0.0', port=5000, debug=True)