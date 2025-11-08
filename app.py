from flask import Flask, render_template, request, redirect, session
from models import db, User, Item, Order
from config import DATABASE_URL, SECRET_KEY
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
app.config['SECRET_KEY'] = SECRET_KEY
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email']
        password = generate_password_hash(request.form['password'])
        user = User(email=email, password=password)
        db.session.add(user)
        db.session.commit()
        return redirect('/login')
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email).first()

        if email == "admin@canteen" and password == "admin123":
            session['user_id'] = 0
            session['is_admin'] = True
            return redirect('/admin')

        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['is_admin'] = False
            return redirect('/orders')

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

@app.route('/orders')
def orders():
    if not session.get('user_id'):
        return redirect('/login')
    items = Item.query.all()
    return render_template('orders.html', items=items)

@app.route('/admin')
def admin_dashboard():
    if not session.get('is_admin'):
        return redirect('/')
    orders = Order.query.all()
    return render_template('admin_dashboard.html', orders=orders)

@app.route('/profile')
def profile():
    if not session.get('user_id'):
        return redirect('/login')
    user = User.query.get(session['user_id'])
    return render_template('profile.html', user=user)

@app.route('/delivery', methods=['GET', 'POST'])
def delivery_form():
    if not session.get('user_id'):
        return redirect('/login')
    if request.method == 'POST':
        user = User.query.get(session['user_id'])
        user.full_name = request.form['full_name']
        user.location = request.form['location']
        user.phone = request.form['phone']
        user.id_picture = request.form['id_picture']
        db.session.commit()
        return redirect('/profile')
    return render_template('delivery_form.html')

if __name__ == "__main__":
    app.run(debug=True)



 
