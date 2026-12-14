
from flask import Flask, jsonify, request

app = Flask(__name__)

# Initial test data
INITIAL_POSTS = {
    1: {
        "id": 1,
        "title": "API Testing",
        "body": "Learning Python and Pytest",
        "userId": 1
    }
}

posts = {
    post_id: post.copy()
    for post_id, post in INITIAL_POSTS.items()
}


# GET: Retrieve a post
@app.route("/posts/<int:post_id>", methods=["GET"])
def get_post(post_id):
    post = posts.get(post_id)

    if post is None:
        return jsonify({"error": "Post not found"}), 404

    return jsonify(post), 200


# POST: Create a new post
@app.route("/posts", methods=["POST"])
def create_post():
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    new_id = max(posts.keys(), default=0) + 1

    new_post = {
        "id": new_id,
        "title": data["title"],
        "body": data.get("body", ""),
        "userId": data.get("userId", 1)
    }

    posts[new_id] = new_post

    return jsonify(new_post), 201


# PUT: Update an existing post
@app.route("/posts/<int:post_id>", methods=["PUT"])
def update_post(post_id):
    if post_id not in posts:
        return jsonify({"error": "Post not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    posts[post_id]["title"] = data["title"]
    posts[post_id]["body"] = data.get("body", "")
    posts[post_id]["userId"] = data.get("userId", 1)

    return jsonify(posts[post_id]), 200


# DELETE: Delete an existing post
@app.route("/posts/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):
    if post_id not in posts:
        return jsonify({"error": "Post not found"}), 404

    del posts[post_id]

    return jsonify({"message": "Post deleted successfully"}), 200


# RESET: Restore initial test data
@app.route("/reset", methods=["POST"])
def reset_data():
    global posts

    posts = {
        post_id: post.copy()
        for post_id, post in INITIAL_POSTS.items()
    }

    return jsonify({
        "message": "Test data reset successfully"
    }), 200


# HEALTH CHECK
@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "message": "API is running"
    }), 200


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
