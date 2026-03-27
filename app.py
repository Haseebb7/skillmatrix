import os
from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from database import init_db, create_user, get_user_by_username, update_password, save_recommendation, get_user_history
from model import recommend_skill

app = Flask(__name__)
app.secret_key = 'super_secret_skillmath_key'

# Initialize database on startup
init_db()

def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash("You need to login first.", "error")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def home():
    if 'user_id' in session:
        return redirect(url_for('index'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = get_user_by_username(username)
        
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash('Login successful!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Wrong username or password.', 'error')

    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Hash password securely
        password_hash = generate_password_hash(password)
        
        if create_user(username, password_hash):
            flash('Account created successfully! Please login.', 'success')
            return redirect(url_for('login'))
        else:
            flash('Username already exists.', 'error')
            
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))

@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        username = request.form['username']
        new_password = request.form['new_password']
        
        user = get_user_by_username(username)
        if user:
            new_hash = generate_password_hash(new_password)
            if update_password(username, new_hash):
                flash('Password updated successfully. Please login.', 'success')
                return redirect(url_for('login'))
        else:
            # According to specs, display wrong username
            flash('Wrong username. Account not found.', 'error')
            
    return render_template('forgot_password.html')

@app.route('/index')
@login_required
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
@login_required
def recommend():
    # Gather form data
    user_input = {
        'Qualifications': request.form.get('qualifications', ''),
        'Skills': request.form.get('skills', ''),
        'Certifications': request.form.get('certifications', ''),
        'Interests': request.form.get('interests', ''),
        'Languages': request.form.get('languages', ''),
        'Subjects': request.form.get('subjects', ''),
        'Preferred_Skill': request.form.get('preferred_skill', '')
    }

    try:
        # Call ML model
        result = recommend_skill(user_input)
        
        # Save to interaction history
        save_recommendation(session['user_id'], user_input, result)
        
        # Display the output securely
        return render_template('result.html', result=result)
    
    except Exception as e:
        flash(f"An error occurred: {str(e)}", "error")
        return redirect(url_for('index'))

@app.route('/history')
@login_required
def history():
    user_history_raw = get_user_history(session['user_id'])
    user_history = []
    
    import ast
    for row in user_history_raw:
        item = dict(row)
        try:
            item['recommended_project'] = ast.literal_eval(item['recommended_project'])
        except (ValueError, SyntaxError):
            item['recommended_project'] = [item['recommended_project']]
        user_history.append(item)
        
    return render_template('history.html', history=user_history)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
