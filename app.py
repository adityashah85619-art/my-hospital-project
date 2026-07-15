from flask import Flask, render_template, request, redirect, flash, session
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "hospital_secret"

# ================= DATABASE =================

conn = sqlite3.connect('hospital.db')
cursor = conn.cursor()

# Patients Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS patients(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    disease TEXT
)
''')

# Doctors Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS doctors(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    specialization TEXT,
    experience TEXT
)
''')

# Pharmacist Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS pharmacist(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    medicine TEXT,
    quantity TEXT
)
''')

# Nursing Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS nursing(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    department TEXT,
    shift TEXT
)
''')

# Appointment Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS appointments(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient TEXT,
    doctor TEXT,
    date TEXT,
    time TEXT
)
''')

# Radiology Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS radiology(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient TEXT,
    test TEXT,
    result TEXT
)
''')

# Billing Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS billing(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient TEXT,
    amount TEXT,
    status TEXT
)
''')

# Contact Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS contacts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    message TEXT
)
''')

conn.commit()
conn.close()

# ================= HOME =================

@app.route('/')
def home():

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM patients")
    total_patients = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM doctors")
    total_doctors = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments")
    total_appointments = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM pharmacist")
    total_pharmacist = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM nursing")
    total_nursing = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM billing")
    total_billing = cursor.fetchone()[0]

    conn.close()

    return render_template(
        'index.html',
        patients=total_patients,
        doctors=total_doctors,
        appointments=total_appointments,
        pharmacist=total_pharmacist,
        nursing=total_nursing,
        billing=total_billing
    )

# ================= PATIENTS =================

@app.route('/patients', methods=['GET', 'POST'])
def patients():

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        name = request.form['name']
        age = request.form['age']
        disease = request.form['disease']

        cursor.execute(
            "INSERT INTO patients(name, age, disease) VALUES (?, ?, ?)",
            (name, age, disease)
        )

        conn.commit()

        flash("Patient Added Successfully")

    search = request.args.get('search')

    if search:
        cursor.execute(
            "SELECT * FROM patients WHERE name LIKE ?",
            ('%' + search + '%',)
        )
    else:
        cursor.execute("SELECT * FROM patients")

    all_patients = cursor.fetchall()

    conn.close()

    return render_template(
        'patients.html',
        patients=all_patients
    )

# ================= EDIT PATIENT =================

@app.route('/edit_patient/<int:id>', methods=['GET', 'POST'])
def edit_patient(id):

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        name = request.form['name']
        age = request.form['age']
        disease = request.form['disease']

        cursor.execute(
            "UPDATE patients SET name=?, age=?, disease=? WHERE id=?",
            (name, age, disease, id)
        )

        conn.commit()
        conn.close()

        flash("Patient Updated Successfully")

        return redirect('/patients')

    cursor.execute(
        "SELECT * FROM patients WHERE id=?",
        (id,)
    )

    patient = cursor.fetchone()

    conn.close()

    return render_template(
        'edit_patient.html',
        patient=patient
    )

# ================= DELETE PATIENT =================

@app.route('/delete/<int:id>')
def delete(id):

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM patients WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    flash("Patient Deleted Successfully")

    return redirect('/patients')

# ================= DOCTORS =================

@app.route('/doctors', methods=['GET', 'POST'])
def doctors():

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        name = request.form['name']
        specialization = request.form['specialization']
        experience = request.form['experience']

        cursor.execute(
            "INSERT INTO doctors(name, specialization, experience) VALUES (?, ?, ?)",
            (name, specialization, experience)
        )

        conn.commit()

        flash("Doctor Added Successfully")

    cursor.execute("SELECT * FROM doctors")

    all_doctors = cursor.fetchall()

    conn.close()

    return render_template(
        'doctors.html',
        doctors=all_doctors
    )

# ================= APPOINTMENTS =================

@app.route('/appointments', methods=['GET', 'POST'])
def appointments():

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        patient = request.form['patient']
        doctor = request.form['doctor']
        date = request.form['date']
        time = request.form['time']

        cursor.execute(
            "INSERT INTO appointments(patient, doctor, date, time) VALUES (?, ?, ?, ?)",
            (patient, doctor, date, time)
        )

        conn.commit()

        flash("Appointment Booked Successfully")

    cursor.execute("SELECT * FROM appointments")

    all_appointments = cursor.fetchall()

    conn.close()

    return render_template(
        'appointments.html',
        appointments=all_appointments
    )

# ================= PHARMACIST =================

@app.route('/pharmacist', methods=['GET', 'POST'])
def pharmacist():

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        name = request.form['name']
        medicine = request.form['medicine']
        quantity = request.form['quantity']

        cursor.execute(
            "INSERT INTO pharmacist(name, medicine, quantity) VALUES (?, ?, ?)",
            (name, medicine, quantity)
        )

        conn.commit()

        flash("Medicine Record Saved")

    cursor.execute("SELECT * FROM pharmacist")

    all_pharmacist = cursor.fetchall()

    conn.close()

    return render_template(
        'pharmacist.html',
        pharmacist=all_pharmacist
    )

# ================= NURSING =================

@app.route('/nursing', methods=['GET', 'POST'])
def nursing():

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        name = request.form['name']
        department = request.form['department']
        shift = request.form['shift']

        cursor.execute(
            "INSERT INTO nursing(name, department, shift) VALUES (?, ?, ?)",
            (name, department, shift)
        )

        conn.commit()

        flash("Nurse Added Successfully")

    cursor.execute("SELECT * FROM nursing")

    all_nursing = cursor.fetchall()

    conn.close()

    return render_template(
        'nursing.html',
        nursing=all_nursing
    )

# ================= RADIOLOGY =================

@app.route('/radiology', methods=['GET', 'POST'])
def radiology():

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        patient = request.form['patient']
        test = request.form['test']
        result = request.form['result']

        cursor.execute(
            "INSERT INTO radiology(patient, test, result) VALUES (?, ?, ?)",
            (patient, test, result)
        )

        conn.commit()

        flash("Radiology Record Saved")

    cursor.execute("SELECT * FROM radiology")

    all_radiology = cursor.fetchall()

    conn.close()

    return render_template(
        'radiology.html',
        radiology=all_radiology
    )

# ================= BILLING =================

@app.route('/billing', methods=['GET', 'POST'])
def billing():

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        patient = request.form['patient']
        amount = request.form['amount']
        status = request.form['status']

        cursor.execute(
            "INSERT INTO billing(patient, amount, status) VALUES (?, ?, ?)",
            (patient, amount, status)
        )

        conn.commit()

        flash("Bill Generated Successfully")

    cursor.execute("SELECT * FROM billing")

    all_billing = cursor.fetchall()

    conn.close()

    return render_template(
        'billing.html',
        billing=all_billing
    )

# ================= LOGIN =================

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        if username == 'admin' and password == 'admin123':

            session['admin'] = True

            flash("Login Successful")

            return redirect('/')

        else:

            flash("Invalid Username or Password")

    return render_template('login.html')

# ================= LOGOUT =================

@app.route('/logout')
def logout():

    session.pop('admin', None)

    flash("Logged Out Successfully")

    return redirect('/login')

# ================= CONTACT =================

@app.route('/contact', methods=['GET', 'POST'])
def contact():

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        cursor.execute(
            "INSERT INTO contacts(name, email, message) VALUES (?, ?, ?)",
            (name, email, message)
        )

        conn.commit()

        flash("Message Sent Successfully")

    cursor.execute("SELECT * FROM contacts")

    all_contacts = cursor.fetchall()

    conn.close()

    return render_template(
        'contact.html',
        contacts=all_contacts
    )
# ================= AI CHATBOT =================

@app.route('/chatbot', methods=['GET', 'POST'])
def chatbot():

    response = ""

    if request.method == 'POST':

        message = request.form['message'].lower()

        if "fever" in message:
            response = "You may have fever. Please consult a doctor."

        elif "headache" in message:
            response = "Take rest and drink enough water."

        elif "cold" in message:
            response = "You may have common cold."

        elif "cough" in message:
            response = "Possible cough symptoms detected."

        else:
            response = "Please consult hospital doctor."

    return render_template(
        'chatbot.html',
        response=response
    )

# ================= REPORT =================

@app.route('/report')
def report():

    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM patients")
    total_patients = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM doctors")
    total_doctors = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments")
    total_appointments = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM billing")
    total_bills = cursor.fetchone()[0]

    conn.close()

    today = datetime.now().strftime("%d-%m-%Y")

    return render_template(
        'report.html',
        patients=total_patients,
        doctors=total_doctors,
        appointments=total_appointments,
        bills=total_bills,
        today=today
    )

# ================= BED MANAGEMENT =================

@app.route('/beds')
def beds():

    bed_data = [
        ["Bed 101", "Available"],
        ["Bed 102", "Occupied"],
        ["Bed 103", "Available"],
        ["Bed 104", "Occupied"]
    ]

    return render_template(
        'beds.html',
        beds=bed_data
    )

# ================= AMBULANCE =================

@app.route('/ambulance', methods=['GET', 'POST'])
def ambulance():

    message = ""

    if request.method == 'POST':

        patient = request.form['patient']
        location = request.form['location']

        message = f"Ambulance Booked Successfully For {patient}"

    return render_template(
        'ambulance.html',
        message=message
    )

# ================= PAYMENT =================

@app.route('/payment', methods=['GET', 'POST'])
def payment():

    success = ""

    if request.method == 'POST':

        patient = request.form['patient']
        amount = request.form['amount']

        success = f"Payment of ₹{amount} Successful For {patient}"

    return render_template(
        'payment.html',
        success=success
    )
# ================= DATABASE FIX =================

conn = sqlite3.connect('hospital.db')
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE appointments ADD COLUMN time TEXT")
except:
    pass

try:
    cursor.execute("ALTER TABLE patients ADD COLUMN phone TEXT")
except:
    pass

try:
    cursor.execute("ALTER TABLE doctors ADD COLUMN phone TEXT")
except:
    pass

try:
    cursor.execute("ALTER TABLE billing ADD COLUMN payment_method TEXT")
except:
    pass

conn.commit()
conn.close()

# ================= RUN APP =================

if __name__ == '__main__':
    app.run(debug=True)