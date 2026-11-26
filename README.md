# Art Gallery 🎨

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)
![Languages](https://img.shields.io/badge/languages-English%20%7C%20فارسی-orange)

A bilingual (Persian and English) art gallery social network built with Flask. Users share their artwork, browse other people's work and comment on posts, all inside a gallery designed to look like a personal diary.

We built this project mainly to learn Flask backend development from the ground up.

## Features

### Backend
- **User accounts**: sign-up and sign-in with users stored in a database
- **Posts**: every user can publish their own artwork
- **Comments**: other users can join in by commenting on posts
- **Explore**: visitors can browse other people's posts without creating an account
- **Database migrations** managed with Flask-Migrate
- **Bilingual**: the whole app is available in both Persian and English

### Frontend
- **Living sign-in panel**: the sign-in page is a canvas that fills itself with random colors, spreading out from a random starting point
- **Diary-style gallery**: all posts and comments live inside a book you can flip through, designed to feel like a diary with each picture clipped onto its page

## Screenshots

### Home page
| English | Persian |
|---|---|
| ![Home page in English](docs/screenshots/home-en.png) | ![Home page in Persian](docs/screenshots/home-fa.jpg) |

### Diary-style gallery
Each post is clipped onto a page of the book, with its comments on the facing page.

| English | Persian |
|---|---|
| ![Gallery book in English](docs/screenshots/gallery-en.jpg) | ![Gallery book in Persian](docs/screenshots/gallery-fa.jpg) |

### Explore
Visitors can flip through everyone's artwork without an account, with each piece labeled with its title and artist.

| Mid page-turn | Pages 9–10 |
|---|---|
| ![Explore book while a page is turning](docs/screenshots/explore-pages-5-6.webp) | ![Explore book open at pages 9 and 10](docs/screenshots/explore-pages-9-10.webp) |

### Living sign-up canvas
The background fills itself with random colors, spreading out from a random starting point.

| Just started | Spreading | Filled |
|---|---|---|
| ![Canvas just starting to spread](docs/screenshots/sign-up-fa-start.jpg) | ![Canvas spreading behind the English sign-up form](docs/screenshots/sign-up-en.jpg) | ![Canvas filling the whole page](docs/screenshots/sign-up-fa-filled.jpg) |

## Getting Started

```bash
# Clone the repository
git clone https://github.com/Mobina-Hejazi/Art-Gallery-Project.git
cd Art-Gallery-Project

# Create and activate a virtual environment
python3 -m venv env
source env/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create the folder for uploaded artwork (it isn't tracked in git)
mkdir -p static/files

# Set up the database (creates the tables, then marks migrations as applied)
python -c "from main import app, db; app.app_context().push(); db.create_all()"
flask --app main db stamp head

# Run the app
flask --app main run
```

Then open http://127.0.0.1:5000 in your browser.

## Built With

- [Flask](https://flask.palletsprojects.com/): backend web framework
- [Flask-Babel](https://python-babel.github.io/flask-babel/): Persian and English translations
- [jQuery 1.4.4](https://jquery.com/)
- [jQuery Easing 1.3](http://gsgd.co.uk/sandbox/jquery/easing/): page-turn animations
- [jQuery Booklet 1.1.0](https://github.com/builtbywill/booklet): the flip-book gallery
- HTML5 Canvas: the animated sign-in panel

## Authors

Built together by **Mobina** and **Arshak**.
