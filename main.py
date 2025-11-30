from flask import Flask, render_template, request, redirect, url_for, session
import json

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Replace with a real secret key

# Load data from JSON files
with open('employees.json') as f:
    employees = json.load(f)

with open('config.json') as f:
    config = json.load(f)

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        employee_id = request.form['employee_id']
        for employee in employees:
            if employee['id'] == employee_id:
                session['employee_id'] = employee_id
                return redirect(url_for('dtr'))
        return 'Invalid Employee ID'
    return render_template('login.html')

@app.route('/dtr')
def dtr():
    if 'employee_id' not in session:
        return redirect(url_for('login'))

    employee_id = session['employee_id']
    employee = next((emp for emp in employees if emp['id'] == employee_id), None)

    # Dummy data for demonstration
    time_records = [
        {'date': '2023-10-27', 'time_in': '08:05', 'time_out': '17:00'},
        {'date': '2023-10-28', 'time_in': '08:10', 'time_out': '17:05'},
    ]

    late_deduction = config['deductions']['late']
    other_deduction = config['deductions']['other']

    total_deduction = 0
    for record in time_records:
        # Dummy late calculation
        if int(record['time_in'].split(':')[1]) > 0:
            total_deduction += late_deduction

    return render_template('dtr.html', employee=employee, records=time_records, total_deduction=total_deduction)

if __name__ == '__main__':
    app.run(debug=True)