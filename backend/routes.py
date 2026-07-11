from flask import request, jsonify
from database import get_db_connection


def register_routes(app):

    # -------------------------
    # Login API
    # -------------------------
    @app.route("/login", methods=["POST"])
    def login():
        data = request.get_json()

        email = data.get("email")
        password = data.get("password")

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (email, password)
        )

        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if user:
            return jsonify({
                "message": "Login Successful",
                "user": user
            }), 200

        return jsonify({
            "message": "Invalid Email or Password"
        }), 401

    # -------------------------
    # Add Employee API
    # -------------------------
    @app.route("/employees", methods=["POST"])
    def add_employee():
        data = request.get_json()

        user_id = data.get("user_id")
        first_name = data.get("first_name")
        last_name = data.get("last_name")
        phone = data.get("phone")
        department_id = data.get("department_id")
        joining_date = data.get("joining_date")

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO employees
            (user_id, first_name, last_name, phone, department_id, joining_date)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                user_id,
                first_name,
                last_name,
                phone,
                department_id,
                joining_date
            )
        )

        conn.commit()

        cursor.close()
        conn.close()

        return jsonify({
            "message": "Employee Added Successfully"
        }), 201
    # -------------------------
# View All Employees API
# -------------------------
    @app.route("/employees", methods=["GET"])
    def get_employees():


        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                e.employee_id,
                e.first_name,
                e.last_name,
                e.phone,
                e.joining_date,
                d.department_name
            FROM employees e
            JOIN departments d
            ON e.department_id = d.department_id
        """)

        employees = cursor.fetchall()

        cursor.close()
        conn.close()

        return jsonify(employees), 200
    # -------------------------
# Apply Leave API
# -------------------------
    @app.route("/leave", methods=["POST"])
    def apply_leave():
        

        data = request.get_json()

        employee_id = data.get("employee_id")
        leave_type = data.get("leave_type")
        start_date = data.get("start_date")
        end_date = data.get("end_date")
        reason = data.get("reason")

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO leave_requests
            (employee_id, leave_type, start_date, end_date, reason)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            employee_id,
            leave_type,
            start_date,
            end_date,
            reason
        ))

        conn.commit()

        cursor.close()
        conn.close()

        return jsonify({
             "message": "Leave Applied Successfully"
        }), 201
    # -------------------------
# View Leave Requests API
# -------------------------
    @app.route("/leave", methods=["GET"])
    def get_leave_requests():

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                lr.leave_id,
                e.first_name,
                e.last_name,
                lr.leave_type,
                lr.start_date,
                lr.end_date,
                lr.reason,
                lr.status,
                lr.applied_date
            FROM leave_requests lr
            JOIN employees e
                ON lr.employee_id = e.employee_id
            ORDER BY lr.leave_id;
        """)

        leave_requests = cursor.fetchall()

        cursor.close()
        conn.close()

        return jsonify(leave_requests), 200