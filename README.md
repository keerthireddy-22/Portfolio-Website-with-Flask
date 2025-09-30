# Portfolio-Website-with-Flask
A personal portfolio site using Python, Flask, HTML, CSS

The portfolio_project is a simple, full-stack application built to host your personal portfolio, using Flask for the back-end logic and HTML/Tailwind CSS for the front-end presentation.

1. app.py (The Brain)
This is the core Python file that uses the Flask framework. It acts as the server's brain by handling all requests from the user's browser:

Routing (@app.route('/')): It tells the server what to do when a user visits the root URL (/). In this case, it calls the home() function, which renders the main portfolio page.

Form Handling (@app.route('/contact', methods=['POST'])): It's specifically configured to listen for data submitted from the contact form. When data arrives, it retrieves the user's name, email, and message, prints them to the console (a stand-in for saving the data), flashes a success message, and directs the user to the thank-you page.

Configuration: It initializes the Flask app and sets a secret_key, which is necessary for secure features like the flash() messages used to display success or error alerts.

2. templates/index.html (The Main View)
This is the main portfolio webpage. It contains all the visual content—your skills, projects, and experience—and is styled using Tailwind CSS for a responsive, clean look.

Jinja Templating: Because this is a Flask template, it uses Jinja syntax ({% ... %} and {{ ... }}) to integrate dynamic content. Specifically, it uses {% with messages = get_flashed_messages(...) %} to display any success or error alerts sent from app.py (like after submitting the contact form).

Contact Form: It contains the HTML form element that is set to submit its data directly to the /contact route defined in app.py.

3. templates/contact.html (The Success Page)
This simple, stylized HTML page is what the user sees immediately after successfully submitting the contact form.

Personalization: It uses Jinja syntax ({{ name }}) to display the user's name, retrieved from the form data by app.py, making the confirmation personalized.

Selected Code: The <svg> code you selected is located here; it serves as a visual checkmark icon to clearly signify that the form submission was successful.
