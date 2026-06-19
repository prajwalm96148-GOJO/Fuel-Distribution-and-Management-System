// ==================== NAME VALIDATION ====================

function validateName(nameField) {
    var name = document.getElementById(nameField).value;
    
    if (!/^[a-zA-Z\s]*$/.test(name)) {
        alert("Name should contain only alphabets and spaces");
        document.getElementById(nameField).value = name.slice(0, -1);
        return false;
    }
    return true;
}

// ==================== EMAIL VALIDATION ====================

function validateEmail(emailField) {
    var email = document.getElementById(emailField).value;
    var pattern = /^[^\s@]+@[^\s@]+\.[a-zA-Z]{2,3}$/;
    
    if (!pattern.test(email)) {
        alert("Please enter a valid email address");
        document.getElementById(emailField).focus();
        return false;
    }
    return true;
}

// Real-time email uniqueness check
function checkEmailExists() {
    var email = document.getElementById("email").value;
    var emailMsg = document.getElementById("emailmsg");
    
    if (email.length > 0) {
        fetch(`/checkemail?email=${email}`)
        .then(response => response.json())
        .then(data => {
            if (data.msg === "Exists") {
                if (emailMsg) {
                    emailMsg.innerHTML = "❌ Email already registered!";
                    emailMsg.style.color = "red";
                }
                document.getElementById("email").value = "";
                document.getElementById("email").focus();
            } else {
                if (emailMsg) {
                    emailMsg.innerHTML = "✓ Email available";
                    emailMsg.style.color = "green";
                }
            }
        })
        .catch(error => console.log("Error:", error));
    } else {
        if (emailMsg) emailMsg.innerHTML = "";
    }
}

// ==================== PHONE NUMBER VALIDATION ====================

let phoneAlerted = false;

function validatePhone(phoneField) {
    var phone = document.getElementById(phoneField).value;
    
    // Remove non-digits
    phone = phone.replace(/[^0-9]/g, '');
    
    // Limit to 10 digits
    if (phone.length > 10) {
        if (!phoneAlerted) {
            alert("Phone number should not exceed 10 digits");
            phoneAlerted = true;
        }
        phone = phone.slice(0, 10);
    } else {
        phoneAlerted = false;
    }
    
    document.getElementById(phoneField).value = phone;
    
    // Check starting digit for 10-digit numbers
    if (phone.length === 10) {
        if (!/^[6-9]/.test(phone)) {
            alert("Phone number must start with 6, 7, 8, or 9");
            document.getElementById(phoneField).value = "";
            document.getElementById(phoneField).focus();
            return false;
        }
    }
    return true;
}

// Real-time phone uniqueness check
function checkPhoneExists() {
    var phone = document.getElementById("phno").value;
    var phoneMsg = document.getElementById("phmsg");
    
    if (phone.length === 10) {
        fetch(`/checkphno?phno=${phone}`)
        .then(response => response.json())
        .then(data => {
            if (data.msg === "Exists") {
                if (phoneMsg) {
                    phoneMsg.innerHTML = "❌ Phone number already registered!";
                    phoneMsg.style.color = "red";
                }
                document.getElementById("phno").value = "";
                document.getElementById("phno").focus();
            } else {
                if (phoneMsg) {
                    phoneMsg.innerHTML = "✓ Phone number available";
                    phoneMsg.style.color = "green";
                }
            }
        })
        .catch(error => console.log("Error:", error));
    } else {
        if (phoneMsg) phoneMsg.innerHTML = "";
    }
}

// ==================== PIN VALIDATION (4 digits) ====================

function validatePin(pinField) {
    var pin = document.getElementById(pinField).value;
    
    if (!/^[0-9]{4}$/.test(pin)) {
        alert("PIN must be exactly 4 digits");
        document.getElementById(pinField).value = "";
        document.getElementById(pinField).focus();
        return false;
    }
    return true;
}

// ==================== PASSWORD VALIDATION WITH STRENGTH METER ====================

function validatePassword(passwordField) {
    var password = document.getElementById(passwordField).value;
    var strength = 0;
    
    // Check length
    if (password.length >= 8) strength++;
    
    // Check for numbers
    if (/\d/.test(password)) strength++;
    
    // Check for lowercase
    if (/[a-z]/.test(password)) strength++;
    
    // Check for uppercase
    if (/[A-Z]/.test(password)) strength++;
    
    // Check for special characters
    if (/[!@#$%^&*(),.?":{}|<>]/.test(password)) strength++;
    
    // Display strength message
    var strengthMsg = document.getElementById("passwordStrength");
    if (strengthMsg) {
        if (password.length === 0) {
            strengthMsg.innerHTML = "";
        } else if (strength <= 2) {
            strengthMsg.innerHTML = "Weak password";
            strengthMsg.style.color = "red";
        } else if (strength <= 4) {
            strengthMsg.innerHTML = "Medium password";
            strengthMsg.style.color = "orange";
        } else {
            strengthMsg.innerHTML = "Strong password";
            strengthMsg.style.color = "green";
        }
    }
    
    return true;
}

function validateConfirmPassword(passwordField, confirmField) {
    var password = document.getElementById(passwordField).value;
    var confirm = document.getElementById(confirmField).value;
    var confirmMsg = document.getElementById("confirmMsg");
    
    if (password !== confirm) {
        if (confirmMsg) {
            confirmMsg.innerHTML = "❌ Passwords do not match!";
            confirmMsg.style.color = "red";
        }
        return false;
    } else {
        if (confirmMsg) {
            confirmMsg.innerHTML = "✓ Passwords match";
            confirmMsg.style.color = "green";
        }
        return true;
    }
}

// ==================== PINCODE VALIDATION (6 digits) ====================

function validatePincode(pincodeField) {
    var pincode = document.getElementById(pincodeField).value;
    
    if (!/^[0-9]{6}$/.test(pincode)) {
        alert("Pincode must be exactly 6 digits");
        document.getElementById(pincodeField).value = "";
        document.getElementById(pincodeField).focus();
        return false;
    }
    return true;
}

// ==================== DATE VALIDATION ====================

function validateDate(dateField) {
    var date = document.getElementById(dateField).value;
    
    if (date === "") {
        alert("Please select a date");
        return false;
    }
    
    // Check if date is not in past
    var selectedDate = new Date(date);
    var today = new Date();
    today.setHours(0, 0, 0, 0);
    
    if (selectedDate < today) {
        alert("Date cannot be in the past");
        document.getElementById(dateField).value = "";
        return false;
    }
    
    return true;
}

// ==================== AMOUNT & QUANTITY VALIDATION ====================

function validateAmount(amountField) {
    var amount = document.getElementById(amountField).value;
    
    if (amount <= 0) {
        alert("Amount must be greater than 0");
        document.getElementById(amountField).value = "";
        document.getElementById(amountField).focus();
        return false;
    }
    return true;
}

function validateQuantity(quantityField) {
    var quantity = document.getElementById(quantityField).value;
    
    if (quantity <= 0) {
        alert("Quantity must be greater than 0");
        document.getElementById(quantityField).value = "";
        document.getElementById(quantityField).focus();
        return false;
    }
    return true;
}

// ==================== ADDRESS VALIDATION ====================

function validateAddress(addressField) {
    var address = document.getElementById(addressField).value;
    
    if (address.trim().length < 10) {
        alert("Please enter a complete address (minimum 10 characters)");
        document.getElementById(addressField).focus();
        return false;
    }
    return true;
}

// ==================== RATING VALIDATION ====================

function validateRating() {
    var rating = document.getElementById("rating");
    if (rating && rating.value === "") {
        alert("Please select a rating");
        return false;
    }
    return true;
}

// ==================== FORM VALIDATIONS ====================

function validateRegistrationForm() {
    if (!validateName("name")) return false;
    if (!validateEmail("email")) return false;
    
    var phone = document.getElementById("phone").value;
    if (phone.length !== 10) {
        alert("Phone number must be 10 digits");
        return false;
    }
    if (!validatePincode("pincode")) return false;
    if (!validateAddress("address")) return false;
    if (!validatePassword("password")) return false;
    if (!validateConfirmPassword("password", "confirm_password")) return false;
    
    return true;
}

function validateLoginForm() {
    var email = document.getElementById("email").value;
    var emailPattern = /^[^\s@]+@[^\s@]+\.[a-zA-Z]{2,3}$/;
    
    if (!emailPattern.test(email)) {
        alert("Please enter a valid email address");
        document.getElementById("email").focus();
        return false;
    }
    
    var password = document.getElementById("password").value;
    if (password.length === 0) {
        alert("Please enter your password");
        document.getElementById("password").focus();
        return false;
    }
    
    return true;
}

function validateBookingForm() {
    if (!validateQuantity("quantity")) return false;
    if (!validatePincode("delivery_pincode")) return false;
    if (!validateAddress("delivery_address")) return false;
    return true;
}

function validateFeedbackForm() {
    var comment = document.getElementById("comment").value;
    if (comment.trim().length < 5) {
        alert("Please provide a detailed feedback (minimum 5 characters)");
        return false;
    }
    return true;
}

function validateFuelPriceForm() {
    var price = document.getElementById("price").value;
    if (price <= 0) {
        alert("Price must be greater than 0");
        return false;
    }
    return true;
}

// ==================== DELETE CONFIRMATION ====================

function confirmDelete(itemName) {
    var result = prompt(`Type "delete" to confirm deletion of ${itemName}`);
    return result === "delete";
}

function confirmBookingCancel() {
    return confirm("Are you sure you want to cancel this booking?");
}

// ==================== REAL-TIME CALCULATIONS ====================

function calculateTotal() {
    var fuelType = document.getElementById("fuel_type");
    var quantity = document.getElementById("quantity");
    var totalDisplay = document.getElementById("total_price");
    var totalInput = document.getElementById("total_amount");
    var pricePerLiter = document.getElementById("price_per_liter");
    
    if (fuelType && quantity && totalDisplay) {
        var selectedFuel = fuelType.value;
        var qty = parseFloat(quantity.value) || 0;
        
        fetch(`/getprice/${selectedFuel}`)
        .then(response => response.json())
        .then(data => {
            var price = data.price;
            var total = qty * price;
            
            if (totalDisplay) {
                totalDisplay.innerHTML = `Total: ₹ ${total.toFixed(2)}`;
            }
            if (totalInput) {
                totalInput.value = total.toFixed(2);
            }
            if (pricePerLiter) {
                pricePerLiter.value = `₹ ${price}/liter`;
            }
        })
        .catch(error => console.log("Error:", error));
    }
}

// ==================== BALANCE CHECK (AJAX) ====================

function checkBalance() {
    fetch('/getbalance')
    .then(response => response.json())
    .then(data => {
        var balanceDisplay = document.getElementById("balance");
        if (balanceDisplay) {
            balanceDisplay.innerHTML = `Your balance is: ₹ ${data.balance}`;
        }
    })
    .catch(error => console.log("Error:", error));
}

// ==================== SEARCH DISTRIBUTORS ====================

function searchDistributors() {
    var pincode = document.getElementById("search_pincode").value;
    
    if (pincode.length === 6) {
        window.location.href = `/customer/viewdistributors?pincode=${pincode}`;
    } else {
        alert("Please enter a valid 6-digit pincode");
    }
}

// ==================== TOGGLE PASSWORD VISIBILITY ====================

function togglePasswordVisibility(passwordFieldId, toggleIconId) {
    var passwordField = document.getElementById(passwordFieldId);
    var toggleIcon = document.getElementById(toggleIconId);
    
    if (passwordField.type === "password") {
        passwordField.type = "text";
        if (toggleIcon) toggleIcon.innerHTML = "🙈";
    } else {
        passwordField.type = "password";
        if (toggleIcon) toggleIcon.innerHTML = "👁️";
    }
}

// ==================== INITIALIZE EVENT LISTENERS ====================

document.addEventListener("DOMContentLoaded", function() {
    // Name field
    var nameField = document.getElementById("name");
    if (nameField) {
        nameField.addEventListener("input", function() { validateName("name"); });
    }
    
    // Email field with real-time uniqueness check
    var emailField = document.getElementById("email");
    if (emailField) {
        emailField.addEventListener("blur", checkEmailExists);
        emailField.addEventListener("input", function() { 
            var msg = document.getElementById("emailmsg");
            if (msg) msg.innerHTML = "";
        });
    }
    
    // Phone field with real-time validation
    var phoneField = document.getElementById("phone");
    if (phoneField) {
        phoneField.addEventListener("input", function() { validatePhone("phone"); });
        phoneField.addEventListener("blur", checkPhoneExists);
    }
    
    // Password field with strength meter
    var passwordField = document.getElementById("password");
    if (passwordField) {
        passwordField.addEventListener("input", function() { validatePassword("password"); });
    }
    
    // Confirm password field
    var confirmField = document.getElementById("confirm_password");
    if (confirmField) {
        confirmField.addEventListener("input", function() { 
            validateConfirmPassword("password", "confirm_password"); 
        });
    }
    
    // Pincode field
    var pincodeField = document.getElementById("pincode");
    if (pincodeField) {
        pincodeField.addEventListener("input", function() { validatePincode("pincode"); });
    }
    
    // Quantity field for booking
    var quantityField = document.getElementById("quantity");
    if (quantityField) {
        quantityField.addEventListener("keyup", calculateTotal);
    }
    
    // Fuel type select for booking
    var fuelTypeSelect = document.getElementById("fuel_type");
    if (fuelTypeSelect) {
        fuelTypeSelect.addEventListener("change", calculateTotal);
    }
});

// ==================== ADDITIONAL LOGIN PAGE VALIDATION ====================

function validateLoginFormOnly() {
    var email = document.getElementById("email").value;
    var password = document.getElementById("password").value;
    
    var emailPattern = /^[^\s@]+@[^\s@]+\.[a-zA-Z]{2,3}$/;
    if (!emailPattern.test(email)) {
        alert("Please enter a valid email address");
        document.getElementById("email").focus();
        return false;
    }
    
    if (password.length === 0) {
        alert("Please enter your password");
        document.getElementById("password").focus();
        return false;
    }
    
    return true;
}