from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/user/<username>')
def show_user_profile(username):
    return render_template('user_profile.html', user=username)

@app.route('/items')
def show_all_items():
    return render_template('all_items.html', items=api_data)
api_data = [{
    'id': 1,
    'name': 'Apple',
    'description': 'A yellow fruit known for being crisp and sweet.'
},

{
    'id': 2,
    'name': 'Banana',
    'description': 'A yellow tropical fruit rich in potassium'
},

{
    'id': 3,
    'name': 'Cherry',
    'description': 'A small, round stone fruit that can be red or black'
},
]

if __name__ == '__main__':
    app.run(debug=True)