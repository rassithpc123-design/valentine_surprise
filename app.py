from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/answer', methods=['POST'])
def answer():
    choice = request.form.get('choice')
    
    if choice == 'yes':
        return redirect(url_for('yes_page'))
    else:
        return redirect(url_for('no_page'))

@app.route('/yes')
def yes_page():
    return render_template('yes_page.html')

@app.route('/no')
def no_page():
    return render_template('no_page.html')

@app.route('/yes-from-no')
def yes_from_no():
    return render_template('yes_page.html')

if __name__ == '__main__':
    app.run(debug=True)
