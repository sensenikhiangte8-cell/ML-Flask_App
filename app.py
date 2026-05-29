from flask import Flask

app = Flask(__name__) # create an object of flask class

@app.route('/') # decorator to specify the route for the home page
def home():
    return "This is Home Page"

@app.route('/aboutus')
def aboutus():
    return "This is a About Us page"

@app.route('/services')
def aboutus():
    return "This is a Services page"

if __name__ =='__main__':
    app.run(debug=True)