from flask import Flask, request, jsonify
import json

app = Flask(__name__)

def ler_dados():
    try:
        with open('produtos.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

@app.route('/produtos', methods=['POST'])
def criar_produto():
    produto = request.get_json()

    if produto is None:
        return jsonify({
            "erro": "Não foi possível obter um JSON válido."
        }), 400

    if not isinstance(produto, dict):
        return jsonify({
            "erro": "Não foi possível obter um JSON sem ser dict"
        }), 400

    if not produto:
        return jsonify({
            "erro": "Não foi possível obter um dicionário vazio"
        }), 400

    if "nome" not in produto or not isinstance(produto["nome"], str):
        return jsonify({
            "erro": "nome é obrigatorio"
        }), 400
    if "categoria" not in produto or not isinstance(produto["categoria"], str):
        return jsonify({
            "erro": "categoria é obrigatorio"
        }), 400

    if "preco" not in produto or not isinstance(produto["preco"], (int, float)) or isinstance(produto["preco"], bool):
        return jsonify({
            "erro": "preço é obritagorio."
        }), 400

    nome = produto["nome"].strip()
    categoria = produto["categoria"].strip()
    preco = produto["preco"]

    produtos = ler_dados()
    novo_id = str(max(map(int, produtos.keys()), default=0) + 1)
    produtos[novo_id] = {
        "nome": nome,
        "preco": preco,
        "categoria": categoria
    }

    with open('produtos.json', 'w', encoding='utf-8') as arquivo:
        json.dump(produtos, arquivo, ensure_ascii=False, indent=4)

    return jsonify({'id': novo_id, **produtos[novo_id]}), 201

@app.route('/produtos', methods=['GET'])
def consultar_produtos():
    produtos_cadrastados = ler_dados()

    return jsonify(produtos_cadrastados), 200

@app.route('/produtos', methods=['PUT'])
def atualizar_produto():
    dado = request.get_json()
    if not isinstance(dado, dict) or not dado or 'nome' not in dado:
        return jsonify({'erro': 'JSON inválido ou nome não informado'}), 400
    
    produtos = ler_dados()

    for chave, produto in produtos.items():
        if produto['nome'] == dado['nome']:
            produtos[chave] = {
                "nome": dado.get('nome', produto['nome']),
                "preco": dado.get('preco', produto['preco']),
                "categoria": dado.get('categoria', produto['categoria'])
            }
            with open('produtos.json', 'w', encoding='utf-8') as arquivo:
                json.dump(produtos, arquivo, ensure_ascii=False, indent=4)
            return jsonify(produtos[chave]), 200

    return jsonify({"erro": "Produto não encontrado"}), 404

@app.route('/produtos/<int:id>', methods=["GET"])
def consultar_produto(id):
    dados = ler_dados()
    chave_id = str(id) # transformar o ID int em str
    produto = dados.get(chave_id) # pegar o ID direto

    if produto:  # se produto estiver na lista, mostrar
        return jsonify(produto), 200
    else:
        return jsonify({'Porduto nao encontrado'}), 404

@app.route('/produtos/<int:id>', methods=['DELETE'])
def excluir_produto(id):
    dado = ler_dados()
    id_exluir = str(id)
    produto = dado.get(id_exluir) # se id selecionado estiver em dado, o dicionario associado é guardado na variável produto
    
    if produto:
            del dado[id_exluir]
            with open('produtos.json', 'w', encoding='utf-8') as arquivo:
                json.dump(dado, arquivo, ensure_ascii=False, indent=4)
            return jsonify(produto), 200
    else:
       return jsonify({"erro": "Produto não encontrado."}), 404

if __name__ =='__main__':
    app.run(debug=True)


