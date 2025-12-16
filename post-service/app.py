from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/posts")
def get_posts():
    return jsonify({"posts": ["Post 1", "Post 2"]})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
