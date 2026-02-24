from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

def load_spells():
    with open("spells.json", "r") as f:
        return json.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/play/<spell_id>')
def play_spell(spell_id):
    spells = load_spells()
    spell = spells.get(spell_id)
    return render_template('play.html', spell=spell)

@app.route('/api/spells')
def get_spells_api():
    return jsonify(load_spells())

@app.route('/cast')
def cast_menu():
    spells = load_spells()
    return render_template('cast.html', spells=spells)

#must be at the end!!
if __name__ == '__main__':
    app.run(debug=True)