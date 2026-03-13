from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

app.secret_key = 'janith'

@app.route('/')
def index():
    """Display the form where user enters their name."""
    return render_template('index.html')

@app.route('/greet', methods=['POST'])
def greet():
    """Handle the POST request: store the name in session and redirect."""
    name = request.form.get('name')
    session['user_name'] = name
    return redirect(url_for('hello'))

@app.route('/hello')
def hello():
    """Display the greeting using the name stored in session."""
    name = session.get('user_name', 'Guest')
    return render_template('hello.html', name=name)

if __name__ == '__main__':
    app.run(debug=True)