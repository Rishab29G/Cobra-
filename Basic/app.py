from flask import Flask  # type: ignore[import-not-found]

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

app.run()