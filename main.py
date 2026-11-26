from flask import Flask, render_template, request, session, redirect, flash, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import secrets
import os
from flask_babel import Babel, _,lazy_gettext as _l, gettext

UPLOAD_FOLDER = 'static/files'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'jfif'}

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["BABEL_DEFAULT_LOCALE"] = 'en'
app.config['BABEL_TRANSLATION_DIRECTORIES'] = './translations'
babel = Babel(app)
db = SQLAlchemy(app)
migrate = Migrate(app, db)

class User(db.Model) :
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(25), unique = True, nullable = False)
    password = db.Column(db.String(150), nullable = False)
    contents = db.relationship('Content', backref = "user")

    def set_pass(self, password) :
        self.password_hash = generate_password_hash(password)
        self.password = self.password_hash
    
    def check_pass(self, password) :
        return check_password_hash(self.password, password)

class Content(db.Model) :
    id = db.Column(db.Integer, primary_key = True)
    file_name = db.Column(db.String(100), nullable = True, unique = True) 
    caption = db.Column(db.String(1000), default = "No caption.")
    like = db.Column(db.Integer, default = 0)
    artname = db.Column(db.String(100))
    comments = db.relationship('Comment', backref = "content")
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def get_address(self):
        return '/' + UPLOAD_FOLDER + '/' + self.file_name

class Comment(db.Model) :
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(25))
    comment = db.Column(db.String(100))
    upvote = db.Column(db.Integer, default = 0)
    content_id = db.Column(db.Integer, db.ForeignKey('content.id'))

@app.route('/')
@app.route('/home')
def home() :
    gettext('Home')
    gettext('Explore')
    gettext('Profile Page')
    gettext('Art Gallery')
    gettext('By Arshak & Mobina')
    gettext('This is a social envirroment that')
    gettext('let creative artists')
    gettext('archieve  and display their works of art')
    gettext('and let others to explore them!')
    gettext('Try It Yourself')
    gettext('Log Out')
    return render_template('Home.html')

def get_locale():
    global lng
    if 'lang' not in session :
        session['lang'] = 'en'
        lng = "فارسی"
    return session['lang']

babel = Babel(app, locale_selector = get_locale)

@app.context_processor
def inject_locale():
    dir = "ltr"
    if(get_locale() == 'fa') :
        dir = "rtl"
    return {'get_locale' : get_locale, 'dir' : dir, 'lng' : lng}

@app.route('/language/<current>/<page>/<name>')
@app.route('/language/<current>/<page>')
def set_lang(current, page, name = "") :
    global lng
    session['lang'] = 'en'
    dir = '/' + page
    lng = "فارسی"
    if current == "en" :
        session['lang'] = 'fa'
        lng = "english"
    if(name != "") :
        dir += '/' + name
    return redirect(dir)

@app.route('/login')
def login() :
    gettext('Login')
    gettext('Sign In')
    gettext('Enter your username')
    gettext('Enter your password')
    gettext("Don't have an account yet?")
    gettext('Logged in Successfully')
    gettext('Wrong username or password.')
    gettext("No such username was found")
    return render_template('login.html')

@app.route('/login-post', methods = ['post'])
def login_post() :
    username = request.form['username']
    password = request.form['password']
    user = User.query.filter_by(username = username).first()
    dir = '/login'
    if user :
        if user.check_pass(password) :
            session['username'] = username
            flash("Logged in Successfully")
            dir = '/page/' + username
        else :
            flash("Wrong username or password.")
    else :
        flash("No such username was found")
    return redirect(dir)

@app.route('/register-post', methods = ['post'])
def register_post() :
    username = request.form['username']
    password = request.form['password']
    confirm = request.form['confirm']
    user = User.query.filter_by(username = username).first()
    dir = '/register'
    if user :
        flash("This username already exist!")
    elif confirm != password :
        flash("your password isn't same with confirmation password")
    else :
        new_user = User(username = username)
        new_user.set_pass(password)
        db.session.add(new_user)
        db.session.commit()
        session['username'] = username
        flash("Registered Successfully")
        dir = '/page/' + username
    return redirect(dir)

@app.route('/register')
def register() :
    gettext('Register')
    gettext('Sign Up')
    gettext('Confirm your password')
    gettext("This username already exist!")
    gettext("your password isn't same with confirmation password")
    gettext("Registered Successfully")
    return render_template('register.html')

def allowed_file(filename) :
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/main-post', methods = ['post'])
def main_post() :
    file = request.files['file']
    artName = request.form['artName']
    caption = request.form['Message']
    dir = '/main.html'
    if file.name == "" :
        flash("nothing uploaded!")
    elif file and allowed_file(file.filename) :
        filename = secure_filename(file.filename)
        user = User.query.filter_by(username = session['username']).first()
        content = Content.query.filter_by(file_name = filename).first()
        if content :
            flash("This Content already exist, either in your account or someone else's.")
        else :
            new_content = Content(file_name = filename, user = user)
            new_content.artname = artName
            new_content.caption = caption
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
            db.session.add(new_content)
            db.session.commit()
            flash("Uploaded successfully.")
            dir = '/page' + '/' + session['username']
    else :
        flash("Please choose image file")
    return redirect(dir)

@app.route('/comment-post/<name>', methods = ['post'])
def comment_post(name) :
    comment = request.form['comment']
    dir = '/page/' + who
    if 'username' not in session :
        flash("You have to login first in order to comment!")
        dir = '/login'
    elif comment == "" :
        flash("You didn't comment anything!")
    else :
        content = Content.query.filter_by(file_name = name).first()
        new_comment = Comment(username = session['username'], comment = comment, content = content)
        db.session.add(new_comment)
        db.session.commit()
        flash("Your comment Uploaded Successfully.")
    return redirect(dir)

@app.route('/page/<username>')
def page(username) :
    gettext('Art Gallery')
    gettext('Upload Your Work Of Art')
    gettext('name of art')
    gettext('Write your caption...')
    gettext("You didn't comment anything!")
    gettext("Your comment Uploaded Successfully.")
    gettext("Nothing uploaded!")
    gettext("This Content already exist, either in your account or someone else's.")
    gettext("Uploaded successfully.")
    gettext('Your Page')
    gettext('Add New Comment.')
    gettext('Send')
    gettext('You have to login first in order to comment!')
    user = User.query.filter_by(username = username).first()
    global who
    who = username
    return render_template('main.html', username = username, user = user, state = ('username' in session and session['username'] == username), who = who)

@app.route('/logout')
def logout() :
    session.clear()
    return redirect('/home')

def get_exp() :
    a = []
    Ok = 1; ind = 0
    l_users = User.query.count()
    while(Ok) :
        Ok = 0
        for i in range(l_users) :
            user = User.query.filter_by(id = i + 1).first()
            print(Content.query.filter_by(user_id = i + 1).count(), ind, l_users, user.username, i)
            if len(user.contents) > ind :
                a.append((user.contents[ind], user.username))
                Ok = 1
        ind += 1
    return a

@app.route('/explore')
def explore() :
    arr = get_exp()
    l = len(arr)
    return render_template('explore.html', get = arr, l = l)

if __name__ == "__main__" :
    with app.app_context() :
        db.create_all()
    app.run()