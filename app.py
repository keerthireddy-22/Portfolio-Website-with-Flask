from flask import Flask, render_template, request, redirect, url_for, flash

# Initialize the Flask application
# IMPORTANT: When running, use 'flask run' or 'python app.py'
app = Flask(__name__)

# NOTE: A secret key is required for using flash messages and sessions.
# In a real application, this should be a long, random string loaded from an environment variable.
app.secret_key = 'super_secret_portfolio_key_12345' 

# --- 1. Set up Flask Routing ---

@app.route('/')
def home():
    """
    Renders the main portfolio page (index.html).
    The content is hardcoded in the HTML template for this simple portfolio.
    """
    return render_template('index.html')

@app.route('/contact', methods=['POST'])
def contact():
    """
    Handles the submission of the contact form.
    In a real-world scenario, you would save this data to a database (like Firestore) 
    or send an email using a service like SendGrid or SMTP.
    """
    if request.method == 'POST':
        # Get data from the submitted form
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        # Simple validation
        if not name or not email or not message:
            # flash message to display error on the home page (requires a redirect)
            flash('All fields are required! Please fill out the form completely.', 'error')
            return redirect(url_for('home'))

        # --- Data Handling Mock ---
        # For this example, we'll just print the data to the console.
        print(f"\n--- NEW CONTACT MESSAGE ---")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Message: {message}")
        print(f"---------------------------\n")

        # Set a success message
        flash(f'Thank you, {name}! Your message has been sent successfully.', 'success')

        # Redirect to a dedicated thank you page (contact.html)
        return render_template('contact.html', name=name)

    # If somehow a GET request hits /contact, just redirect them home
    return redirect(url_for('home'))

# The following is needed if you run the script directly (python app.py)
if __name__ == '__main__':
    # Running in debug mode reloads the server automatically on code changes
    app.run(debug=True)