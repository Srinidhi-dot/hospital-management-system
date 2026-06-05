from flask import Flask, render_template, request, redirect, session, send_file
import mysql.connector
from reportlab.pdfgen import canvas
import os

app = Flask(__name__)
app.secret_key = "hospital_secret"

db = mysql.connector.connect(
    host="localhost",
    user="your-username",
    password="your password",
    database="hospital_db"
)

cursor = db.cursor()

# Home
@app.route('/')
def home():
    return render_template('index.html')

# Register
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        sql = "INSERT INTO users(username, password) VALUES(%s,%s)"
        val = (username, password)
        cursor.execute(sql, val)
        db.commit()

        return redirect('/login')

    return render_template('register.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        sql = "SELECT * FROM users WHERE username=%s AND password=%s"
        val = (username, password)

        cursor.execute(sql, val)
        user = cursor.fetchone()

        if user:
            session['username'] = username
            return redirect('/dashboard')

    return render_template('login.html')

# Dashboard
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# Patients
@app.route('/patients', methods=['GET', 'POST'])
def patients():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        gender = request.form['gender']
        disease = request.form['disease']
        phone = request.form['phone']

        sql = """
        INSERT INTO patients(name, age, gender, disease, phone)
        VALUES(%s,%s,%s,%s,%s)
        """

        val = (name, age, gender, disease, phone)

        cursor.execute(sql, val)
        db.commit()

    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()

    return render_template('patients.html', patients=data)

# Appointments
@app.route('/appointments', methods=['GET', 'POST'])
def appointments():

    if request.method == 'POST':
        patient_name = request.form['patient_name']
        doctor_name = request.form['doctor_name']
        appointment_date = request.form['appointment_date']
        appointment_time = request.form['appointment_time']

        sql = """
        INSERT INTO appointments(patient_name, doctor_name,
        appointment_date, appointment_time)
        VALUES(%s,%s,%s,%s)
        """

        val = (
            patient_name,
            doctor_name,
            appointment_date,
            appointment_time
        )

        cursor.execute(sql, val)
        db.commit()

    cursor.execute("SELECT * FROM appointments")
    data = cursor.fetchall()

    return render_template('appointments.html', appointments=data)

# Prescriptions
@app.route('/prescriptions', methods=['GET', 'POST'])
def prescriptions():

    if request.method == 'POST':
        patient_name = request.form['patient_name']
        doctor_name = request.form['doctor_name']
        medicines = request.form['medicines']
        notes = request.form['notes']

        sql = """
        INSERT INTO prescriptions
        (patient_name, doctor_name, medicines, notes)
        VALUES(%s,%s,%s,%s)
        """

        val = (
            patient_name,
            doctor_name,
            medicines,
            notes
        )

        cursor.execute(sql, val)
        db.commit()

    cursor.execute("SELECT * FROM prescriptions")
    data = cursor.fetchall()

    return render_template('prescriptions.html', prescriptions=data)

# Billing
@app.route('/billing', methods=['GET', 'POST'])
def billing():

    if request.method == 'POST':
        patient_name = request.form['patient_name']
        amount = request.form['amount']
        payment_status = request.form['payment_status']

        sql = """
        INSERT INTO billing(patient_name, amount, payment_status)
        VALUES(%s,%s,%s)
        """

        val = (
            patient_name,
            amount,
            payment_status
        )

        cursor.execute(sql, val)
        db.commit()

    cursor.execute("SELECT * FROM billing")
    data = cursor.fetchall()

    return render_template('billing.html', billing=data)

# PDF Report
@app.route('/generate_report/<int:id>')
def generate_report(id):

    cursor.execute("SELECT * FROM patients WHERE id=%s", (id,))
    patient = cursor.fetchone()

    filename = f"reports/patient_{id}.pdf"

    c = canvas.Canvas(filename)

    c.drawString(100, 800, "Hospital Medical Report")
    c.drawString(100, 760, f"Patient Name: {patient[1]}")
    c.drawString(100, 740, f"Age: {patient[2]}")
    c.drawString(100, 720, f"Gender: {patient[3]}")
    c.drawString(100, 700, f"Disease: {patient[4]}")
    c.drawString(100, 680, f"Phone: {patient[5]}")

    c.save()

    return send_file(filename, as_attachment=True)

# Logout
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect('/')

@app.route('/admin')
def admin():
    return render_template('admin.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)