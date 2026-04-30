from flask import Flask, render_template_string
import mysql.connector
import os

app = Flask(__name__)

def get_db():
  return mysql.connector.connect(
    host=os.environ.get('DB_HOST', 'db'),
    user=os.environ.get('DB_USER', 'root'),
    password=os.environ.get('DB_PASSWORD', 'password'),
    database=os.environ.get('DB_NAME', 'studentsdb')
  )

@app.route('/')
def home():
  try:
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS students (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100))")
    cursor.execute("INSERT INTO students (name) VALUES ('Alice'), ('Bob'), ('Charlie') ON DUPLICATE KEY UPDATE name=name")
    conn.commit()
    cursor.execute("SELECT name FROM students")
    students = cursor.fetchall()
    html = "<h1>🐳 Docker App Working!</h1><h2>Students:</h2>"
    for s in students:
      html += f"<p>✅ {s[0]}</p>"
    return html
  except Exception as e:
    return f"Connecting to DB... retry in 5 sec: {e}"

if __name__ == '__main__':
  app.run(host='0.0.0.0', port=5000, debug=True)
