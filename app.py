from flask import Flask, send_from_directory

app = Flask(__name__)


@app.get("/")
@app.get("/index.html")
def home():
    return send_from_directory(app.root_path, "index.html")


if __name__ == "__main__":
    app.run(port=5050)
