from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/save_data', methods=['POST'])
def save_data():
    regno = request.form.get('regno')
    name = request.form.get('name')        # ❗ fixed
    standard = request.form.get('class')
    math = request.form.get('math')
    science = request.form.get('science')
    computer = request.form.get('computer')

    print(regno, name, standard, math, science, computer)

    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
