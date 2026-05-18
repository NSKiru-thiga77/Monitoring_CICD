from flask import Flask

app = Flask(__name__)

 # This is the route for the home page of the web application. When a user accesses the root URL, this function will be called.
@app.route('/')     
def home():
    return "Hi!, This is Kiruthiga, DevOps Monitoring Project Running!"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8081)