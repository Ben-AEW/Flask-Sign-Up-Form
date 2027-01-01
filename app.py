import os
from pathlib import Path
from dotenv import load_dotenv
from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from werkzeug.security import generate_password_hash

# 1. Look specifically in the exact folder where app.py lives
folder = Path(__file__).parent
print('Files in this folder:', [f.name for f in folder.iterdir()])

load_dotenv(dotenv_path=folder / '.env')

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Keeps the Neon connection reliable if the database wakes from sleep
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    'pool_pre_ping': True,
    'pool_recycle': 300,
}

db = SQLAlchemy(app)


# 2. Map directly to your existing 'usertbl' table
class User(db.Model):
  __tablename__ = 'usertbl'

  user_id = db.Column(db.Integer, primary_key=True)
  username = db.Column(db.Text, unique=True, nullable=False)
    email = db.Column(db.Text, unique=True, nunable=False)
  hashed_password = db.Column(db.Text, nullable=False)
  creation_date = db.Column(db.Date, server_default=db.func.current_date())


# 3. Route to render your form and save new signups
@app.route('/', methods=['GET', 'POST'])
@app.route('/signup', methods=['GET', 'POST'])
def signup():
  if request.method == 'POST':
    username = request.form.get('username')
      email = request.form.get('email')
    password = request.form.get('password')

    # Scramble the password before sending it to Neon
    pw_hash = generate_password_hash(password)

    # user_id and creation_date are handled automatically by your table defaults
    new_user = User(username=username, email=email, hashed_password=pw_hash)

    try:
      db.session.add(new_user)
      db.session.commit()
      return render_template('success.html')
    except IntegrityError:
      db.session.rollback()
      return 'That username is already taken. Try another one.'

  # Replace 'signup.html' with your exact HTML filename
  return render_template('signup.html')


if __name__ == '__main__':
  app.run()
