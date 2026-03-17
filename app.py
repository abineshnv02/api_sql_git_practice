from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

# Configure your MySQL connection
db_config = {
    'host': 'localhost',
    'user': 'api_user', # Use your MySQL username
    'password': 'password123', 
    'database': 'practice_db'
}

@app.route('/')
def get_users():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(rows)
    except Exception as e:
        return str(e), 500

if __name__ == '__main__':
    app.run(debug=True)
