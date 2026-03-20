from flask import Flask, jsonify, request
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
    
# --- NEW TASK 1: SEARCH FOR A SPECIFIC USER (GET by ID) ---
@app.route('/user/<int:user_id>')
def get_single_user(user_id):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        # Using %s to prevent SQL Injection - a key API developer skill!
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if row:
            return jsonify(row)
        return jsonify({"message": "User not found"}), 404
    except Exception as e:
        return str(e), 500

# --- NEW TASK 2: ADD A NEW USER (POST) ---
@app.route('/add_user', methods=['POST'])
def add_user():
    try:
        # This grabs the JSON data you send to the API
        data = request.get_json()
        new_name = data.get('name')

        if not new_name:
            return jsonify({"error": "Name is required"}), 400

        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (name) VALUES (%s)", (new_name,))
        conn.commit() # Don't forget to commit changes to the DB!
        cursor.close()
        conn.close()
        
        return jsonify({"message": f"Successfully added {new_name}!"}), 201
    except Exception as e:
        return str(e), 500
    
@app.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):          #added 20march2026
    conn = None
    cursor = None
    try:
        # 1. Establish a fresh connection
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        
        # 2. Execute the DELETE command
        # We use %s to prevent SQL Injection (Security Best Practice)
        sql = "DELETE FROM users WHERE id = %s"
        cursor.execute(sql, (user_id,))
        
        # 3. Commit the change to the database
        conn.commit()
        
        # 4. Check if a row was actually deleted
        if cursor.rowcount == 0:
            # If the ID doesn't exist, return 404 (Not Found)
            return jsonify({"error": f"User with ID {user_id} does not exist."}), 404
            
        # 5. Return success message
        return jsonify({"message": f"User {user_id} deleted successfully!"}), 200

    except Exception as e:
        # If the database crashes, return 500 (Server Error)
        return jsonify({"error": str(e)}), 500
        
    finally:
        # 6. Crucial step: Always close the connection
        if cursor:
            cursor.close()
        if conn:
            conn.close()

if __name__ == '__main__':
    app.run(debug=True)
