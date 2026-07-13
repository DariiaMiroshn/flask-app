from flask import Flask, render_template

app = Flask(__name__)

books_data = [
    {"title": "Duna", "author": "Frank Herbert", "genre": "Science fiction novel"},
    {"title": "Atomic Habit", "author": "James Clear", "genre": "Personal development"},
    {"title": "The Housemaid", "author": "Freida McFadden", "genre": "Psychological thriller, Mystery"},
    {"title": "Harry Potter", "author": "Joanne Rowling", "genre": "Young/Adult fantasy"}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/books')
def books():
    return render_template('items.html', books_list = books_data)

@app.route('/about')
def about():
    return "My books collection"

if __name__ == '__main__':
    app.run(debug=True)