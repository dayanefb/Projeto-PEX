from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    resultado_simples = None
    resultado_jogo = None

    if request.method == "POST":
        acao = request.form.get("acao")

        if acao == "simples":
            numero = int(request.form.get("numero"))

            if numero % 2 == 0:
                resultado_simples = f"O número {numero} é par."
            else:
                resultado_simples = f"O número {numero} é ímpar."

        elif acao == "jogo":
            escolha = request.form.get("escolha")
            jogador = int(request.form.get("jogador"))
            computador = random.randint(1, 5)

            soma = jogador + computador

            if soma % 2 == 0:
                resultado = "par"
            else:
                resultado = "impar"

            if escolha == resultado:
                vencedor = "Você ganhou!"
            else:
                vencedor = "O computador ganhou!"

            resultado_jogo = {
                "jogador": jogador,
                "computador": computador,
                "soma": soma,
                "resultado": "par" if resultado == "par" else "ímpar",
                "vencedor": vencedor
            }

    return render_template(
        "index.html",
        resultado_simples=resultado_simples,
        resultado_jogo=resultado_jogo
    )

if __name__ == "__main__":
    app.run(debug=True)