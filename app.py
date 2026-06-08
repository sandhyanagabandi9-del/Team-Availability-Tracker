from flask import Flask, render_template, request

app = Flask(__name__)

team_data = []

@app.route('/', methods=['GET', 'POST'])
def home():

    if request.method == 'POST':

        name = request.form['name']
        team = request.form['team']
        status = request.form['status']

        team_data.append({
            'name': name,
            'team': team,
            'status': status
        })

    return render_template(
        'index.html',
        members=team_data
    )

if __name__ == '__main__':
    app.run(debug=True)