from flask import Flask, render_template, request, jsonify, redirect, url_for

app = Flask(__name__)

# ОСНОВНЫЕ РОУТЫ

@app.route('/')
@app.route('/')
def index():
    return redirect(url_for('intro'))

@app.route('/intro')
def intro():
    return render_template('intro.html')

@app.route('/prologue')
def prologue():
    return render_template('prologue.html')

# ЗНАКОМСТВО
@app.route('/name')
def name_page():
    return render_template('name.html')

@app.route('/name/save', methods=['POST'])
def name_save():
    # Имя теперь сохраняется в localStorage на клиенте
    data = request.get_json()
    name = data.get('name', '').strip()
    if not name or len(name) > 20:
        return jsonify({"status": "error", "message": "Некорректное имя"})
    return jsonify({"status": "ok", "name": name})

# РАБОЧИЙ СТОЛ И ЛОКАЦИИ

@app.route('/main')
def main():
    return render_template('main.html')

@app.route('/stories')
def stories():
    return render_template('stories.html')

@app.route('/chest')
def chest():
    return render_template('chest.html')

@app.route('/feathers')
def feathers():
    return render_template('feathers.html')

# ИСТОРИИ

@app.route('/story/commander')
def story_commander():
    return render_template('story.html')

@app.route('/story2')
def story2():
    return render_template('story2.html')

@app.route('/story3')
def story3():
    return render_template('story3.html')

if __name__ == '__main__':
    app.run(debug=True)