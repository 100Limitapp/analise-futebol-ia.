from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Dados dos times por liga
times_por_liga = {
    "Europa": {
        "Premier League": ["Manchester City", "Liverpool", "Chelsea", "Arsenal", "Manchester United"],
        "La Liga": ["Barcelona", "Real Madrid", "Atlético Madrid", "Sevilla", "Valencia"],
        "Serie A": ["Juventus", "Inter Milan", "AC Milan", "Napoli", "Roma"],
        "Bundesliga": ["Bayern Munich", "Borussia Dortmund", "RB Leipzig", "Bayer Leverkusen", "Wolfsburg"],
        "Ligue 1": ["PSG", "Lyon", "Marseille", "Lille", "Monaco"]
    },
    "América do Sul": {
        "Brasileirão": ["Flamengo", "Palmeiras", "Atlético-MG", "Corinthians", "São Paulo"],
        "Libertadores": ["Flamengo", "Palmeiras", "River Plate", "Boca Juniors", "Atlético-MG"],
        "Argentino": ["Boca Juniors", "River Plate", "Racing", "Independiente", "San Lorenzo"],
        "Chileno": ["Colo-Colo", "Universidad de Chile", "Universidad Católica", "Audax Italiano", "Unión Española"],
        "Colombiano": ["Atlético Nacional", "Millonarios", "América de Cali", "Deportivo Cali", "Junior"]
    }
}

@app.route('/')
def index():
    return render_template('index.html', continentes=list(times_por_liga.keys()))

@app.route('/ligas/<continente>')
def obter_ligas(continente):
    if continente in times_por_liga:
        return {"ligas": list(times_por_liga[continente].keys())}
    return {"ligas": []}

@app.route('/times/<continente>/<liga>')
def obter_times(continente, liga):
    if continente in times_por_liga and liga in times_por_liga[continente]:
        return {"times": times_por_liga[continente][liga]}
    return {"times": []}

@app.route('/analisar', methods=['POST'])
def analisar():
    data = request.json
    time = data.get('time', '')
    
    # Simular análise dos últimos 5 jogos
    vitorias = random.randint(2, 5)
    empates = random.randint(0, 2)
    derrotas = 5 - vitorias - empates
    gols_feitos = random.randint(5, 15)
    gols_sofridos = random.randint(3, 10)
    
    forma = "ÓTIMA" if vitorias >= 4 else "BOA" if vitorias >= 3 else "REGULAR" if vitorias >= 2 else "RUIM"
    previsao = "FAVORITO" if vitorias >= 3 else "EQUILIBRADO" if vitorias >= 2 else "UNDERDOG"
    
    analise = {
        "time": time,
        "vitorias": vitorias,
        "empates": empates,
        "derrotas": derrotas,
        "gols_feitos": gols_feitos,
        "gols_sofridos": gols_sofridos,
        "media_gols_feitos": round(gols_feitos / 5, 1),
        "media_gols_sofridos": round(gols_sofridos / 5, 1),
        "saldo_gols": gols_feitos - gols_sofridos,
        "forma": forma,
        "previsao": previsao
    }
    
    return analise

if __name__ == '__main__':
    app.run(debug=True)