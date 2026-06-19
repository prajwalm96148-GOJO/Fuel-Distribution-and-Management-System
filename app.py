from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from functools import wraps
from dbtransaction import Dbtransactions
from decimal import Decimal

app = Flask(__name__)
app.secret_key = "fuel_distribution_secret_key"

# ==================== DECORATORS ====================

def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please login first")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrapper

def admin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'user_type' not in session or session['user_type'] != 'admin':
            flash("Admin access required")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrapper

def distributor_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'user_type' not in session or session['user_type'] != 'distributor':
            flash("Distributor access required")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrapper

def customer_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'user_type' not in session or session['user_type'] != 'customer':
            flash("Customer access required")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrapper

# ==================== PUBLIC ROUTES ====================

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/about')
def about():
    return render_template("about_us.html")

@app.route('/viewfeedbacks')
def viewfeedbacks():
    feedbacks = Dbtransactions().getAllFeedbacks()
    return render_template("view_feedbacks.html", feedbacks=feedbacks)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        city = request.form['city']
        pincode = request.form['pincode']
        address = request.form['address']
        password = request.form['password']
        user_type = request.form['user_type']
        
        Dbtransactions().registerUser(name, email, phone, city, pincode, address, password, user_type)
        flash("Registration successful! Please login.")
        return redirect(url_for('login'))
    
    return render_template("register.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user_type = request.form['user_type']
        
        user = Dbtransactions().validateLogin(email, password, user_type)
        
        if user:
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_type'] = user['user_type']
            
            flash(f"Welcome {user['name']}!")
            
            if user['user_type'] == 'admin':
                return redirect(url_for('admin_dashboard'))
            elif user['user_type'] == 'distributor':
                return redirect(url_for('distributor_dashboard'))
            else:
                return redirect(url_for('customer_dashboard'))
        else:
            flash("Invalid credentials!")
            return redirect(url_for('login'))
    
    return render_template("login.html")

@app.route('/logout')
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for('login'))

# ==================== ADMIN ROUTES ====================

@app.route('/admin/dashboard')
@login_required
@admin_required
def admin_dashboard():
    distributors = Dbtransactions().getAllDistributors()
    return render_template("admin_dashboard.html", distributors=distributors)

@app.route('/admin/adddistributor', methods=['GET', 'POST'])
@login_required
@admin_required
def add_distributor():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        city = request.form['city']
        pincode = request.form['pincode']
        address = request.form['address']
        password = request.form['password']
        
        Dbtransactions().addDistributor(None, name, email, phone, city, pincode, address, password)
        flash("Distributor added successfully!")
        return redirect(url_for('admin_dashboard'))
    
    return render_template("add_distributor.html")

@app.route('/admin/deletedistributor/<int:distributor_id>')
@login_required
@admin_required
def delete_distributor(distributor_id):
    Dbtransactions().deleteDistributor(distributor_id)
    flash("Distributor deleted successfully!")
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/viewcustomers')
@login_required
@admin_required
def view_customers():
    from dbconnection import Database
    
    try:
        conn = Database().dbconnection()
        db = conn.cursor()
        
        # Get all customers
        db.execute("""
            SELECT id, name, email, phone, city, pincode, address, 
                   DATE_FORMAT(created_at, '%d-%m-%Y %H:%i') as created_date
            FROM users 
            WHERE user_type = 'customer'
            ORDER BY id DESC
        """)
        
        customers_data = db.fetchall()
        conn.close()
        
        # Print debug info to console
        print("=" * 50)
        print(f"Found {len(customers_data)} customers")
        for c in customers_data:
            print(f"ID: {c[0]}, Name: {c[1]}, Email: {c[2]}")
        print("=" * 50)
        
        customer_list = []
        for row in customers_data:
            customer_list.append({
                'id': row[0],
                'name': row[1] if row[1] else 'Not Provided',
                'email': row[2] if row[2] else 'Not Provided',
                'phone': row[3] if row[3] else 'Not Provided',
                'city': row[4] if row[4] else 'Not Provided',
                'pincode': row[5] if row[5] else 'Not Provided',
                'address': row[6] if row[6] else 'Not Provided',
                'created_at': row[7] if row[7] else 'Not Provided'
            })
        
        return render_template("view_customers.html", customers=customer_list)
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        flash("Error loading customers")
        return redirect(url_for('admin_dashboard'))

# ==================== DISTRIBUTOR ROUTES ====================

@app.route('/distributor/dashboard')
@login_required
@distributor_required
def distributor_dashboard():
    return render_template("distributor_dashboard.html")

@app.route('/distributor/addfuelprice', methods=['GET', 'POST'])
@login_required
@distributor_required
def add_fuel_price():
    if request.method == 'POST':
        fuel_type = request.form['fuel_type']
        price = request.form['price']
        
        Dbtransactions().addFuelPrice(fuel_type, price)
        flash("Fuel price added/updated successfully!")
        return redirect(url_for('view_fuel_prices'))
    
    return render_template("add_fuel_price.html")

@app.route('/distributor/viewfuelprices')
@login_required
@distributor_required
def view_fuel_prices():
    prices = Dbtransactions().getFuelPrices()
    return render_template("view_fuel_prices.html", prices=prices)

@app.route('/distributor/viewbookings')
@login_required
@distributor_required
def view_bookings():
    bookings = Dbtransactions().getDistributorBookings(session['user_id'])
    return render_template("view_bookings.html", bookings=bookings)

@app.route('/distributor/updatebookingstatus/<int:booking_id>/<status>')
@login_required
@distributor_required
def update_booking_status(booking_id, status):
    # Check if booking is already processed
    current_status = Dbtransactions().getBookingStatus(booking_id)
    
    if current_status in ['accepted', 'rejected']:
        flash(f"Booking already {current_status}! Cannot change.", "error")
        return redirect(url_for('view_bookings'))
    
    Dbtransactions().updateBookingStatus(booking_id, status)
    flash(f"Booking {status} successfully!", "success")
    return redirect(url_for('view_bookings'))

@app.route('/distributor/viewrevenue')
@login_required
@distributor_required
def view_revenue():
    revenue = Dbtransactions().getDistributorRevenue(session['user_id'])
    return render_template("view_revenue.html", revenue=revenue)

# ==================== CUSTOMER ROUTES ====================

@app.route('/customer/dashboard')
@login_required
@customer_required
def customer_dashboard():
    return render_template("customer_dashboard.html")

@app.route('/customer/viewdistributors', methods=['GET', 'POST'])
@login_required
@customer_required
def view_distributors():
    if request.method == 'POST':
        pincode = request.form.get('pincode')
        if pincode:
            distributors = Dbtransactions().getDistributorsByPincode(pincode)
        else:
            distributors = Dbtransactions().getAllDistributors()
    else:
        distributors = Dbtransactions().getAllDistributors()
    
    return render_template("view_distributors.html", distributors=distributors)

@app.route('/customer/bookfuel/<int:distributor_id>', methods=['GET', 'POST'])
@login_required
@customer_required
def book_fuel(distributor_id):
    if request.method == 'POST':
        try:
            fuel_type = request.form['fuel_type']
            quantity = float(request.form['quantity'])
            delivery_pincode = request.form['delivery_pincode']
            delivery_address = request.form['delivery_address']
            mode_of_payment = request.form['mode_of_payment']
            
            # Get fuel price (returns Decimal from MySQL)
            price_per_liter_decimal = Dbtransactions().getFuelPrice(fuel_type)
            
            # Convert Decimal to float for calculation
            price_per_liter = float(price_per_liter_decimal)
            
            # Calculate total amount
            total_amount = price_per_liter * quantity
            
            # Create booking
            booking_id = Dbtransactions().createBooking(
                session['user_id'], 
                distributor_id, 
                fuel_type, 
                quantity, 
                price_per_liter, 
                total_amount, 
                delivery_pincode, 
                delivery_address, 
                mode_of_payment
            )
            
            # Redirect to payment page based on mode of payment
            if mode_of_payment == 'Card':
                return redirect(url_for('card_payment', booking_id=booking_id, amount=total_amount, distributor_id=distributor_id))
            elif mode_of_payment == 'UPI':
                return redirect(url_for('upi_payment', booking_id=booking_id, amount=total_amount, distributor_id=distributor_id))
            else:
                # Net Banking or other
                flash("Booking created successfully! Please complete payment.", "success")
                return redirect(url_for('my_bookings'))
            
        except Exception as e:
            print(f"Error in booking: {e}")
            flash("Error creating booking. Please try again.")
            return redirect(url_for('book_fuel', distributor_id=distributor_id))
    
    # GET request - display booking form
    distributor = Dbtransactions().getUserById(distributor_id)
    fuel_prices = Dbtransactions().getFuelPrices()
    
    # Convert Decimal prices to float for template display
    for fuel in fuel_prices:
        fuel['price'] = float(fuel['price'])
    
    return render_template("book_fuel.html", distributor=distributor, fuel_prices=fuel_prices)

# ==================== PAYMENT ROUTES ====================

@app.route('/customer/payment/card/<int:booking_id>/<float:amount>/<int:distributor_id>')
@login_required
@customer_required
def card_payment(booking_id, amount, distributor_id):
    """Display card payment page"""
    return render_template("card_payment.html", booking_id=booking_id, amount=amount, distributor_id=distributor_id)

@app.route('/customer/payment/upi/<int:booking_id>/<float:amount>/<int:distributor_id>')
@login_required
@customer_required
def upi_payment(booking_id, amount, distributor_id):
    """Display UPI payment page"""
    return render_template("upi_payment.html", booking_id=booking_id, amount=amount, distributor_id=distributor_id)

@app.route('/make_payment', methods=['POST'])
@login_required
@customer_required
def make_payment():
    """Process payment"""
    booking_id = request.form.get('booking_id')
    amount = request.form.get('amount')
    payment_method = request.form.get('payment_method')
    
    # In real application, integrate with payment gateway here
    # For demo, just mark payment as successful
    
    # Update payment status in database
    Dbtransactions().updatePaymentStatus(booking_id, 'Paid')
    
    flash(f"Payment of ₹{amount} successful via {payment_method.upper()}!", "success")
    return redirect(url_for('my_bookings'))

@app.route('/customer/mybookings')
@login_required
@customer_required
def my_bookings():
    bookings = Dbtransactions().getCustomerBookings(session['user_id'])
    return render_template("my_bookings.html", bookings=bookings)

@app.route('/customer/givefeedback', methods=['GET', 'POST'])
@login_required
@customer_required
def give_feedback():
    if request.method == 'POST':
        rating = int(request.form['rating'])
        comment = request.form['comment']
        
        Dbtransactions().addFeedback(session['user_id'], rating, comment)
        flash("Feedback submitted successfully!")
        return redirect(url_for('customer_dashboard'))
    
    return render_template("give_feedback.html")

# ==================== AJAX ROUTES ====================

@app.route('/getprice/<fuel_type>')
def get_price(fuel_type):
    try:
        price = Dbtransactions().getFuelPrice(fuel_type)
        price_float = float(price) if price else 0
        return jsonify({"price": price_float})
    except Exception as e:
        print(f"Error getting price: {e}")
        return jsonify({"price": 0, "error": str(e)})

@app.route('/checkemail')
def checkemail():
    email = request.args.get('email')
    res = Dbtransactions().checkemail(email)
    return jsonify({"msg": res})

@app.route('/checkphno')
def checkphno():
    phno = request.args.get('phno')
    res = Dbtransactions().checkphno(phno)
    return jsonify({"msg": res})

# ==================== FORGOT PASSWORD ROUTES ====================

@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form['email']
        user_type = request.form['user_type']
        
        # Check if user exists
        user = Dbtransactions().getUserByEmailAndType(email, user_type)
        
        if user:
            # Generate reset token
            import secrets
            token = secrets.token_urlsafe(32)
            
            # For demo, show reset link (in production, send email)
            reset_link = url_for('reset_password', token=token, email=email, user_type=user_type, _external=True)
            
            flash(f"Password reset link: {reset_link}", "success")
        else:
            flash("No account found with this email and user type", "error")
        
        return redirect(url_for('forgot_password'))
    
    return render_template("forgot_password.html")

@app.route('/reset_password', methods=['GET', 'POST'])
def reset_password():
    if request.method == 'POST':
        token = request.form.get('token')
        email = request.form.get('email')
        user_type = request.form.get('user_type')
        new_password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validate passwords
        if new_password != confirm_password:
            flash("Passwords do not match!", "error")
            return redirect(url_for('reset_password', token=token, email=email, user_type=user_type))
        
        if len(new_password) < 4:
            flash("Password must be at least 4 characters!", "error")
            return redirect(url_for('reset_password', token=token, email=email, user_type=user_type))
        
        # Update password
        success = Dbtransactions().updatePassword(email, user_type, new_password)
        
        if success:
            flash("Password reset successful! Please login with your new password.", "success")
            return redirect(url_for('login'))
        else:
            flash("Error resetting password. Please try again.", "error")
            return redirect(url_for('forgot_password'))
    
    # GET request - display reset password form
    token = request.args.get('token')
    email = request.args.get('email')
    user_type = request.args.get('user_type')
    
    if not token or not email or not user_type:
        flash("Invalid reset link", "error")
        return redirect(url_for('forgot_password'))
    
    return render_template("reset_password.html", token=token, email=email, user_type=user_type)

if __name__ == "__main__":
    app.run(debug=True)