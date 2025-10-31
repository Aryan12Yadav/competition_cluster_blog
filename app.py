from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Simple in-memory posts list (for demo). Production me DB use karo.
posts = [
    {"id": 1, "title": "Welcome to My Blog", "content": "This is the first post!"},
    {"id": 2, "title": "Flask + CI/CD", "content": "Automating deployments with GitHub Actions."}
]

def get_next_id():
    if not posts:
        return 1
    return max(p["id"] for p in posts) + 1

@app.route('/')
def home():
    # newest first
    ordered = sorted(posts, key=lambda p: p["id"], reverse=True)
    return render_template("index.html", posts=ordered)

@app.route('/post/<int:post_id>')
def view_post(post_id):
    post = next((p for p in posts if p["id"] == post_id), None)
    if not post:
        return "Post not found", 404
    return render_template("view_post.html", post=post)

@app.route('/add', methods=['GET', 'POST'])
def add_post():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        if not title or not content:
            # simplistic error handling
            return render_template("add_post.html", error="Title and content required", title=title, content=content)
        new_post = {"id": get_next_id(), "title": title, "content": content}
        posts.append(new_post)
        return redirect(url_for('home'))
    return render_template("add_post.html")

@app.route('/health')
def health():
    return {"status": "ok"}, 200

if __name__ == '__main__':
    # For local development only
    app.run(host='0.0.0.0', port=5000, debug=True)
