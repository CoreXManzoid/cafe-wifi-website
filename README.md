# ☕ Coffee & Wifi - Cafe Finder Web App

A responsive Flask web application that helps users find, add, and explore cafes based on their location, wifi availability, power socket access, and more.

## 🌐 Features

- 🧭 Home page with navigation to all features  
- 🗃️ View all cafes in a responsive table  
- 🎲 Get a random cafe with card-style display  
- 📍 Search cafes by city (case-insensitive)  
- ➕ Add new cafes with image & map URLs  
- ⚠️ Flash messages for no search results  
- ✨ Mobile-friendly with Bootstrap 5  
- 🗃️ SQLite database with SQLAlchemy ORM

## 📷 Preview

![Preview](https://i.ibb.co/MksvCXXY/wifi-cafe.jpg)

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/cafe-wifi-website.git
cd cafe-finder
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt`, here's a basic one:

```text
Flask
Flask-Bootstrap
Flask-WTF
Flask-SQLAlchemy
WTForms
```

### 4. Run the App

```bash
python app.py
```

Visit in browser: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## 📁 Project Structure

```
cafe-finder/
│
├── static/
│   └── css/
│       └── styles.css
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── cafes.html
│   ├── add.html
│   ├── random_cafe.html
│   └── search.html
│
├── app.py
├── instance/CafeDATABASE.db
└── README.md
```

## 📌 Usage Guide

| Page         | URL         | Function                         |
|--------------|-------------|----------------------------------|
| Home         | `/`         | Navigate to all features         |
| All Cafes    | `/cafes`    | View all cafes in table format   |
| Random Cafe  | `/random`   | View a randomly selected cafe    |
| Add Cafe     | `/add`      | Submit a new cafe via a form     |
| Search Cafe  | `/search`   | Search cafes by city             |

## 🧠 Tech Stack

- Python 3.10+
- Flask
- Flask-Bootstrap
- Flask-WTF
- Flask-SQLAlchemy
- WTForms
- SQLite

## ✍️ Customization Ideas

- Add edit/delete options for cafes (Upgraded in second commmit)
- Add user login/registration  
- Implement REST API for external use  
- Deploy on Render, PythonAnywhere, or Railway  
- Add pagination to `/cafes` list

## 🛡 License

This project is licensed under the [MIT License](LICENSE).

## 🙋‍♂️ Author

**Muhammad Hammad Ashraf** the developer of **CoreXManzoid**  
Built with ❤️ using Flask & Bootstrap.  
Feel free to fork or contribute!
