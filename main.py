from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><b>Bold statement</b><p>para</p></html>"


@app.route("/about")
def help():
    return "<html><h1>heading</h1><h2>heading2</h2></html>"


@app.route("/index")
def index():
    return render_template('index.html')

    
@app.route('/about')
def about():
    return render_template('about.html')



# GET and POST page

@app.route('/getpage', methods=['GET'])
def getpage():
    return render_template('getpage.html')



@app.route('/form', methods=['GET', 'POST'])
def  form():
    if request.method == 'POST':
        # pass
        name = request.method['name']
        return f'Hello {name}'
    return render_template('form.html')





if __name__ == "__main__":
    app.run(debug=True)