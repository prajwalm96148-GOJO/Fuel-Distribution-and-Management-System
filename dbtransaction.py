from dbconnection import Database

class Dbtransactions:

    # ==================== USER MANAGEMENT ====================
    
    def registerUser(self, name, email, phone, city, pincode, address, password, user_type):
        con = Database().dbconnection()
        db = con.cursor()
        
        query = """
        INSERT INTO users(name, email, phone, city, pincode, address, password, user_type)
        VALUES(%s, %s, %s, %s, %s, %s, %s, %s)
        """
        db.execute(query, (name, email, phone, city, pincode, address, password, user_type))
        
        user_id = db.lastrowid
        con.commit()
        con.close()
        
        return user_id

    def validateLogin(self, email, password, user_type):
        con = Database().dbconnection()
        db = con.cursor()
        
        query = """
        SELECT id, name, user_type FROM users 
        WHERE email = %s AND password = %s AND user_type = %s
        """
        db.execute(query, (email, password, user_type))
        rs = db.fetchone()
        con.close()
        
        if rs:
            return {"id": rs[0], "name": rs[1], "user_type": rs[2]}
        return None

    def getUserById(self, user_id):
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("SELECT id, name, email, phone, city, pincode, address FROM users WHERE id = %s", (user_id,))
        rs = db.fetchone()
        con.close()
        
        if rs:
            return {"id": rs[0], "name": rs[1], "email": rs[2], "phone": rs[3], 
                    "city": rs[4], "pincode": rs[5], "address": rs[6]}
        return None

    # ==================== DISTRIBUTOR MANAGEMENT ====================
    
    def addDistributor(self, user_id, name, email, phone, city, pincode, address, password):
        con = Database().dbconnection()
        db = con.cursor()
        
        query1 = """
        INSERT INTO users(name, email, phone, city, pincode, address, password, user_type)
        VALUES(%s, %s, %s, %s, %s, %s, %s, 'distributor')
        """
        db.execute(query1, (name, email, phone, city, pincode, address, password))
        
        con.commit()
        con.close()

    def getAllDistributors(self):
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("SELECT id, name, email, phone, city, pincode, address FROM users WHERE user_type = 'distributor'")
        rs = db.fetchall()
        con.close()
        
        distributors = []
        for row in rs:
            distributors.append({
                "id": row[0], "name": row[1], "email": row[2], "phone": row[3],
                "city": row[4], "pincode": row[5], "address": row[6]
            })
        return distributors

    def deleteDistributor(self, distributor_id):
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("DELETE FROM users WHERE id = %s AND user_type = 'distributor'", (distributor_id,))
        con.commit()
        con.close()

    def getDistributorsByPincode(self, pincode):
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("SELECT id, name, email, phone, city, pincode, address FROM users WHERE user_type = 'distributor' AND pincode = %s", (pincode,))
        rs = db.fetchall()
        con.close()
        
        distributors = []
        for row in rs:
            distributors.append({
                "id": row[0], "name": row[1], "email": row[2], "phone": row[3],
                "city": row[4], "pincode": row[5], "address": row[6]
            })
        return distributors

    # ==================== FUEL PRICE MANAGEMENT ====================
    
    def addFuelPrice(self, fuel_type, price):
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("SELECT id FROM fuel_prices WHERE fuel_type = %s", (fuel_type,))
        rs = db.fetchone()
        
        if rs:
            db.execute("UPDATE fuel_prices SET price = %s, updated_at = NOW() WHERE fuel_type = %s", (price, fuel_type))
        else:
            db.execute("INSERT INTO fuel_prices(fuel_type, price) VALUES(%s, %s)", (fuel_type, price))
        
        con.commit()
        con.close()

    def getFuelPrices(self):
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("SELECT id, fuel_type, price, updated_at FROM fuel_prices ORDER BY fuel_type")
        rs = db.fetchall()
        con.close()
        
        prices = []
        for row in rs:
            prices.append({
                "id": row[0], "fuel_type": row[1], "price": float(row[2]), "updated_at": row[3]
            })
        return prices

    def getFuelPrice(self, fuel_type):
        con = Database().dbconnection()
        db = con.cursor()
    
        db.execute("SELECT price FROM fuel_prices WHERE fuel_type = %s", (fuel_type,))
        rs = db.fetchone()
        con.close()
    
        if rs:
            return float(rs[0])
        return 0.0

    # ==================== BOOKING MANAGEMENT ====================
    
    def createBooking(self, customer_id, distributor_id, fuel_type, quantity, price, total_amount, 
                      delivery_pincode, delivery_address, mode_of_payment):
        con = Database().dbconnection()
        db = con.cursor()
        
        query = """
        INSERT INTO bookings(customer_id, distributor_id, fuel_type, quantity, price, total_amount, 
                              delivery_pincode, delivery_address, mode_of_payment, status)
        VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, 'pending')
        """
        db.execute(query, (customer_id, distributor_id, fuel_type, quantity, price, total_amount,
                          delivery_pincode, delivery_address, mode_of_payment))
        
        booking_id = db.lastrowid
        con.commit()
        con.close()
        
        return booking_id

    def getCustomerBookings(self, customer_id):
        con = Database().dbconnection()
        db = con.cursor()
        
        query = """
        SELECT b.id, b.fuel_type, b.quantity, b.price, b.total_amount, b.delivery_pincode, 
               b.delivery_address, b.mode_of_payment, b.status, b.booking_date,
               u.name as dist_name, u.email as dist_email, u.phone as dist_phone, u.address as dist_address
        FROM bookings b
        JOIN users u ON b.distributor_id = u.id
        WHERE b.customer_id = %s
        ORDER BY b.booking_date DESC
        """
        db.execute(query, (customer_id,))
        rs = db.fetchall()
        con.close()
        
        bookings = []
        for row in rs:
            bookings.append({
                "id": row[0], "fuel_type": row[1], "quantity": row[2], "price": row[3],
                "total_amount": row[4], "delivery_pincode": row[5], "delivery_address": row[6],
                "mode_of_payment": row[7], "status": row[8], "booking_date": row[9],
                "dist_name": row[10], "dist_email": row[11], "dist_phone": row[12], "dist_address": row[13]
            })
        return bookings

    def getDistributorBookings(self, distributor_id):
        con = Database().dbconnection()
        db = con.cursor()
        
        query = """
        SELECT b.id, b.fuel_type, b.quantity, b.price, b.total_amount, b.delivery_pincode, 
               b.delivery_address, b.mode_of_payment, b.status, b.booking_date,
               u.name as cust_name, u.email as cust_email, u.phone as cust_phone
        FROM bookings b
        JOIN users u ON b.customer_id = u.id
        WHERE b.distributor_id = %s
        ORDER BY b.booking_date DESC
        """
        db.execute(query, (distributor_id,))
        rs = db.fetchall()
        con.close()
        
        bookings = []
        for row in rs:
            bookings.append({
                "id": row[0], "fuel_type": row[1], "quantity": row[2], "price": row[3],
                "total_amount": row[4], "delivery_pincode": row[5], "delivery_address": row[6],
                "mode_of_payment": row[7], "status": row[8], "booking_date": row[9],
                "cust_name": row[10], "cust_email": row[11], "cust_phone": row[12]
            })
        return bookings

    def updateBookingStatus(self, booking_id, status):
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("UPDATE bookings SET status = %s WHERE id = %s", (status, booking_id))
        con.commit()
        con.close()

    def getBookingStatus(self, booking_id):
        """Get current status of a booking"""
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("SELECT status FROM bookings WHERE id = %s", (booking_id,))
        rs = db.fetchone()
        con.close()
        
        return rs[0] if rs else None

    def getBookingById(self, booking_id):
        """Get complete booking details by ID"""
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("SELECT * FROM bookings WHERE id = %s", (booking_id,))
        rs = db.fetchone()
        con.close()
        
        if rs:
            return {
                "id": rs[0],
                "customer_id": rs[1],
                "distributor_id": rs[2],
                "fuel_type": rs[3],
                "quantity": rs[4],
                "price": rs[5],
                "total_amount": rs[6],
                "delivery_pincode": rs[7],
                "delivery_address": rs[8],
                "mode_of_payment": rs[9],
                "status": rs[10],
                "booking_date": rs[11]
            }
        return None

    def getDistributorRevenue(self, distributor_id):
        con = Database().dbconnection()
        db = con.cursor()
        
        query = """
        SELECT DATE(booking_date) as date, fuel_type, SUM(quantity) as total_quantity, SUM(total_amount) as total_price
        FROM bookings
        WHERE distributor_id = %s AND status = 'accepted'
        GROUP BY DATE(booking_date), fuel_type
        ORDER BY date DESC
        """
        db.execute(query, (distributor_id,))
        rs = db.fetchall()
        con.close()
        
        revenue = []
        for row in rs:
            revenue.append({
                "date": row[0], "fuel_type": row[1], "total_quantity": row[2], "total_price": row[3]
            })
        return revenue

    # ==================== PAYMENT MANAGEMENT ====================
    
    def updatePaymentStatus(self, booking_id, status):
        """Update payment status of a booking"""
        con = Database().dbconnection()
        db = con.cursor()
        
        # Check if payment_status column exists, if not add it
        try:
            db.execute("ALTER TABLE bookings ADD COLUMN payment_status VARCHAR(20) DEFAULT 'Pending'")
            con.commit()
        except:
            pass  # Column already exists
        
        db.execute("UPDATE bookings SET payment_status = %s WHERE id = %s", (status, booking_id))
        con.commit()
        con.close()
        return True

    def getPaymentStatus(self, booking_id):
        """Get payment status of a booking"""
        con = Database().dbconnection()
        db = con.cursor()
        
        try:
            db.execute("SELECT payment_status FROM bookings WHERE id = %s", (booking_id,))
            rs = db.fetchone()
            con.close()
            return rs[0] if rs else 'Pending'
        except:
            con.close()
            return 'Pending'

    # ==================== FEEDBACK MANAGEMENT ====================
    
    def addFeedback(self, user_id, rating, comment):
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("INSERT INTO feedback(user_id, rating, comment) VALUES(%s, %s, %s)", 
                   (user_id, rating, comment))
        con.commit()
        con.close()

    def getAllFeedbacks(self):
        con = Database().dbconnection()
        db = con.cursor()
        
        query = """
        SELECT f.id, u.name, u.email, f.rating, f.comment, f.created_at
        FROM feedback f
        JOIN users u ON f.user_id = u.id
        ORDER BY f.created_at DESC
        """
        db.execute(query)
        rs = db.fetchall()
        con.close()
        
        feedbacks = []
        for row in rs:
            feedbacks.append({
                "id": row[0], "name": row[1], "email": row[2], "rating": row[3],
                "comment": row[4], "created_at": row[5]
            })
        return feedbacks

    # ==================== EMAIL/PHONE CHECK ====================
    
    def checkemail(self, email):
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("SELECT email FROM users WHERE email = %s", (email,))
        rs = db.fetchone()
        con.close()
        
        return "Exists" if rs else "Not Exists"
    
    def checkphno(self, phno):
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("SELECT phone FROM users WHERE phone = %s", (phno,))
        rs = db.fetchone()
        con.close()
        
        return "Exists" if rs else "Not Exists"

    # ==================== PASSWORD MANAGEMENT ====================

    def getUserByEmailAndType(self, email, user_type):
        """Get user by email and user type"""
        con = Database().dbconnection()
        db = con.cursor()
        
        db.execute("SELECT id, name, email FROM users WHERE email = %s AND user_type = %s", (email, user_type))
        rs = db.fetchone()
        con.close()
        
        if rs:
            return {"id": rs[0], "name": rs[1], "email": rs[2]}
        return None

    def updatePassword(self, email, user_type, new_password):
        """Update user password"""
        con = Database().dbconnection()
        db = con.cursor()
        
        try:
            db.execute("UPDATE users SET password = %s WHERE email = %s AND user_type = %s", 
                       (new_password, email, user_type))
            con.commit()
            affected = db.rowcount
            con.close()
            return affected > 0
        except Exception as e:
            print(f"Error updating password: {e}")
            con.close()
            return False