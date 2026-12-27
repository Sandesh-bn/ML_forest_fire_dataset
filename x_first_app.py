from flask import Flask


'''
    creates an instance of flask     lass
    whichwill create WSGI (Web server gateway interface) application
'''
app = Flask(__name__  )

@app.route('/')
def welcome():
    return "Wecome to flask course lesson monkey"


@app.route('/help')
def help():
    return "Help me PLS"


@app.route("/index")
def index():
    return render_template('index.html')

    

if __name__ == "__main__":
    app.run(debug=True)