from flask import Flask, render_template, request, redirect, url_for, session, flash
import requests
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from functools import lru_cache

app = Flask(__name__)
app.secret_key = 'super_secret_key_b2'

# ATTENTION : INSÉRER VOTRE CLÉ API ICI. NE PAS PARTAGER PUBLIQUEMENT.
API_KEY = "CLEF_API_BALDONTLIE"  # Remplacez par votre clé API réelle
HEADERS = {"Authorization": API_KEY}
BASE_URL = "https://api.balldontlie.io/v1"

def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password TEXT)''')
    conn.commit()
    conn.close()

init_db()

# --- Système de mise en cache des requêtes API ---
API_CACHE = {}

def fetch_api(url):
    """Effectue la requête API, mais ne met en cache que les réussites (Code 200)."""
    # 1. Si on a déjà téléchargé cette URL avec succès, on renvoie la mémoire
    if url in API_CACHE:
        return 200, API_CACHE[url]
    
    # 2. Sinon, on interroge l'API
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        
        try:
            data = resp.json()
        except ValueError:
            print(f"[DEBUG API] L'API n'a pas renvoyé de JSON valide. Code reçu : {resp.status_code}")
            data = {}
        
        # 3. ON NE MEMORISE QUE SI C'EST UN SUCCES (Code 200)
        if resp.status_code == 200:
            API_CACHE[url] = data
            
        return resp.status_code, data

    except requests.exceptions.Timeout:
        print(f"[DEBUG API] Timeout (délai dépassé) pour l'URL : {url}")
        return 504, {}
    except Exception as e:
        print(f"[DEBUG API] Erreur inattendue pour l'URL {url} : {e}")
        return 500, {}

def handle_api_response(status_code, json_data, default_type=list):
    """Gère les erreurs API et affiche un message à l'utilisateur si besoin."""
    if status_code == 200:
        return json_data.get('data', default_type())
    elif status_code == 429:
        flash("Attention : Limite de requêtes API atteinte. Veuillez patienter quelques secondes.", "warning")
    else:
        flash(f"Erreur de communication avec l'API (Code: {status_code}).", "danger")
    
    return default_type()

@app.before_request
def require_login():
    allowed_routes = ['login', 'register']
    if request.endpoint not in allowed_routes and 'user_id' not in session and request.endpoint != 'static':
        return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = sqlite3.connect('database.db')
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()
        if user and check_password_hash(user[2], password):
            session['user_id'] = user[0]
            session['username'] = user[1]
            return redirect(url_for('vitrine'))
        flash('Identifiants incorrects', 'danger')
    return render_template('login.html', is_register=False)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])
        try:
            conn = sqlite3.connect('database.db')
            conn.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
            conn.commit()
            conn.close()
            flash('Compte créé avec succès. Connectez-vous !', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Ce nom utilisateur existe déjà.', 'danger')
    return render_template('login.html', is_register=True)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/')
def vitrine():
    return render_template('vitrine.html')

@app.route('/players')
def players():
    status, json_data = fetch_api(f"{BASE_URL}/players?per_page=30")
    data = handle_api_response(status, json_data, list)
    return render_template('players.html', players=data)

@app.route('/players/<int:player_id>')
def player_detail(player_id):
    status, json_data = fetch_api(f"{BASE_URL}/players/{player_id}")
    player = handle_api_response(status, json_data, dict)
    return render_template('player_detail.html', p=player)

@app.route('/teams')
def teams():
    status, json_data = fetch_api(f"{BASE_URL}/teams")
    data = handle_api_response(status, json_data, list)
    return render_template('teams.html', teams=data)

@app.route('/teams/<int:team_id>')
def team_detail(team_id):
    status_team, json_team = fetch_api(f"{BASE_URL}/teams/{team_id}")
    team = handle_api_response(status_team, json_team, dict)
    
    # Récupération élargie pour maximiser les chances de trouver les joueurs de l'équipe
    status_players, json_players = fetch_api(f"{BASE_URL}/players?per_page=100")
    all_players = handle_api_response(status_players, json_players, list)
    
    team_players = [p for p in all_players if p.get('team', {}).get('id') == team_id]
    
    return render_template('team_detail.html', t=team, players=team_players)

@app.route('/games')
def games():
    status, json_data = fetch_api(f"{BASE_URL}/games?per_page=30")
    data = handle_api_response(status, json_data, list)
    return render_template('games.html', games=data)

@app.route('/games/<int:game_id>')
def game_detail(game_id):
    status, json_data = fetch_api(f"{BASE_URL}/games/{game_id}")
    game = handle_api_response(status, json_data, dict)
    return render_template('game_detail.html', g=game)

@app.template_filter('formatdate')
def formatdate(value, format='%d/%m/%Y'):
    if not value:
        return ""
    try:
        dt = datetime.strptime(value.split('T')[0], '%Y-%m-%d')
        return dt.strftime(format)
    except:
        return value

if __name__ == '__main__':
    app.run(debug=True)