from flask import Flask, request, jsonify, render_template
import mysql.connector

app = Flask(__name__)

# הגדרות חיבור למסד הנתונים
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_PASSWORD", # שנה לסיסמה שלך
    "database": "mechina_db"
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

# --- נתיבי CRUD ---

# 1. קבלת כל המועמדים (Read)
@app.route('/api/candidates', methods=['GET'])
def get_candidates():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM candidates")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(rows)

# 2. הוספת מועמד חדש (Create)
@app.route('/api/candidates', methods=['POST'])
def add_candidate():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """INSERT INTO candidates 
               (first_name, last_name, phone, identity_number, email, school, notes) 
               VALUES (%s, %s, %s, %s, %s, %s, %s)"""
    
    values = (data['first_name'], data['last_name'], data['phone'], 
              data['identity_number'], data['email'], data['school'], data['notes'])
    
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Candidate added successfully"}), 201

# 3. עדכון פרטי מועמד (Update)
@app.route('/api/candidates/<int:id>', methods=['PUT'])
def update_candidate(id):
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """UPDATE candidates SET 
               first_name=%s, last_name=%s, phone=%s, identity_number=%s, 
               email=%s, school=%s, notes=%s, status=%s
               WHERE id=%s"""
    
    values = (data['first_name'], data['last_name'], data['phone'], 
              data['identity_number'], data['email'], data['school'], 
              data['notes'], data.get('status', 'coordination'), id)
    
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Updated successfully"})

# 4. מחיקת מועמד (Delete)
@app.route('/api/candidates/<int:id>', methods=['DELETE'])
def delete_candidate(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM candidates WHERE id=%s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)