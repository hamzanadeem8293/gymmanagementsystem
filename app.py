from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Dummy data
users = {}
trainers = []
members = []
payments = []

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route('/membership')
def membership():
    return render_template('membership.html')

@app.route('/membership-plans')
def membership_plans():
    plans = [
        {"name": "Basic", "price": "$30/month"},
        {"name": "Standard", "price": "$50/month"},
        {"name": "Premium", "price": "$70/month"}
    ]
    return render_template('membership_plans.html', plans=plans)

@app.route('/trainers', methods=['GET', 'POST'])
def trainer_management():
    if request.method == 'POST':
        name = request.form['name']
        specialty = request.form['specialty']
        trainers.append({"name": name, "specialty": specialty})
        flash("Trainer added successfully!", "success")
    return render_template('trainer_management.html', trainers=trainers)

@app.route('/attendance', methods=['GET', 'POST'])
def attendance():
    if request.method == 'POST':
        member_name = request.form['member_name']
        status = request.form['status']
        members.append({"name": member_name, "status": status})
        flash("Attendance marked!", "success")
    return render_template('attendance.html', members=members)

@app.route('/payments', methods=['GET', 'POST'])
def payments_page():
    if request.method == 'POST':
        member_name = request.form['member_name']
        amount = request.form['amount']
        payments.append({"member": member_name, "amount": amount})
        flash("Payment recorded!", "success")
    return render_template('payments.html', payments=payments)

@app.route('/dashboard')
def dashboard():
    total_members = len(members)
    total_trainers = len(trainers)
    total_payments = sum([float(p["amount"]) for p in payments])
    return render_template('dashboard.html', 
                           total_members=total_members, 
                           total_trainers=total_trainers,
                           total_payments=total_payments)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username] == password:
            flash('Login Successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'danger')
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users:
            flash('Username already exists!', 'danger')
        else:
            users[username] = password
            flash('Signup Successful! Please login.', 'success')
            return redirect(url_for('login'))
    return render_template('signup.html')


if __name__ == "__main__":
    app.run(debug=True)
