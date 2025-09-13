from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

DATA_FILE = 'posts.json'

def load_posts():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_posts(posts):
    with open(DATA_FILE, 'w') as f:
        json.dump(posts, f)

@app.route('/api/posts', methods=['GET'])
def get_posts():
    posts = load_posts()
    return jsonify(posts[::-1])

@app.route('/api/posts', methods=['POST'])
def add_post():
    data = request.get_json()
    name = data.get('name', 'Anonymous')
    message = data.get('message', '')
    if not message.strip():
        return jsonify({'error': 'Empty post'}), 400
    post = {'name': name, 'message': message}
    posts = load_posts()
    posts.append(post)
    save_posts(posts)
    return jsonify(post), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
