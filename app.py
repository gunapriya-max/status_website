
from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

conn = sqlite3.connect('status.db')
c = conn.cursor()
c.execute('''
CREATE TABLE IF NOT EXISTS status_table (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    task TEXT,
    status TEXT
)
''')
conn.commit()
conn.close()


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    task = request.form.get('task')
    status = request.form.get('status')

    conn = sqlite3.connect('status.db')
    c = conn.cursor()
    c.execute("INSERT INTO status_table (name, task, status) VALUES (?, ?, ?)",
              (name, task, status))
    conn.commit()
    conn.close()
@app.route('/view')
def view_data():
    # Connect to database
    conn = sqlite3.connect('status.db')
    c = conn.cursor()
    c.execute("SELECT * FROM status_table")
    rows = c.fetchall()
    conn.close()

    # Show data as simple text
    return str(rows)

    return "Submitted successfully!"

if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True)
