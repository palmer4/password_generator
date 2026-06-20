from flask import Flask, render_template, request

app = Flask(__name__)

# Serves the HTML form
@app.route('/')
def index():
    return render_template('form.html')

# Handles the form submission
@app.route('/process', methods=['POST'])
def process_data():
    # Extract data from the HTML form
    user_input = request.form['input_field_name']
    
    # Run your Python script/logic here
    result = (user_input)
    
    # Return the result to the user
    return f"Result: {result}"   