# Flask packages
from flask import Flask, render_template, redirect, url_for, request, flash
# bootstrap5
from flask_bootstrap import Bootstrap5
# flask database
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
# flask form
from flask_wtf import FlaskForm
from wtforms import StringField, validators as v, SubmitField, SelectField, URLField, FloatField
from wtforms.validators import DataRequired, URL

from random import choice

#--------------- Creating and initilizing database-----------------#
class Base(DeclarativeBase):
    pass

app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///CafeDATABASE.db"


db = SQLAlchemy(model_class=Base)
db.init_app(app)
bootstrap = Bootstrap5(app)

class Cafes(db.Model):
    id : Mapped[int] = mapped_column(Integer, primary_key=True)
    Cafe: Mapped[str] = mapped_column(String, nullable=False)
    Location_URL: Mapped[str] = mapped_column(String, nullable=False)
    Image_URL: Mapped[str] = mapped_column(String, nullable=False)
    Location: Mapped[str] = mapped_column(String, nullable=False)
    Wifi: Mapped[str] = mapped_column(String, nullable=False)
    Power: Mapped[str] = mapped_column(String, nullable=False)
    Call: Mapped[str] = mapped_column(String, nullable=False)
    Seats: Mapped[str] = mapped_column(String, nullable=False)
    Coffee_Price: Mapped[float] = mapped_column(Float, nullable=False)
    
with app.app_context():
    db.create_all()

# create the flask form for add and update cafe.
class CafeForm(FlaskForm):
    cafe = StringField('Cafe name', validators=[DataRequired(), v.Length(min=3)])
    location_url = URLField('Add location URL from Google Maps', validators=[DataRequired(), URL(message="Please enter a valid URL.")])
    image = URLField('Add image URL', validators=[DataRequired(), URL(message="Please enter a valid URL.")])
    location = StringField('Enter the City Location', validators=[DataRequired()])
    wifi = SelectField('Wifi Availibility', choices=['✅' , '✘'], validators=[DataRequired()])
    call = SelectField('Calling Availbility', choices=['✅' , '✘'], validators=[DataRequired()])
    power = SelectField('Socket Availbility', choices=['✅' , '✘'], validators=[DataRequired()])
    seats = StringField('No. of seats available', validators=[DataRequired()])
    coffee_price = StringField('Coffe_price', validators=[DataRequired()])
    submit = SubmitField('Submit')

#------------------ Flask routes ----------------------#
@app.route("/")
def home():
    return render_template("index.html")


@app.route('/add', methods=['GET', 'POST'])
def add_cafe():
    form = CafeForm()
    if form.validate_on_submit():
        with app.app_context():
            new_cafe = Cafes(Cafe=form.cafe.data.capitalize(),
                             Location_URL=form.location_url.data,
                             Image_URL=form.image.data,
                             Location=form.location.data,
                             Wifi= form.wifi.data,
                             Call= form.call.data,
                             Power = form.power.data,
                             Seats = form.seats.data,
                             Coffee_Price = form.coffee_price.data)
            db.session.add(new_cafe)
            db.session.commit()
            return redirect(url_for('cafes'))
    return render_template('add.html', form=form)


@app.route('/cafes')
def cafes():
    with app.app_context():
        cafes = db.session.execute(db.select(Cafes)).scalars().all()
    return render_template('cafes.html', cafes=cafes)

@app.route('/random')
def random_cafe():
    with app.app_context():
        cafes = db.session.execute(db.select(Cafes)).scalars().all()
        random_cafe = choice(cafes)
    return render_template('random_cafe.html', cafe=random_cafe)

@app.route('/search', methods=['GET', 'POST'])
def search():
    if request.method == 'POST':
        location = request.form.get('search').capitalize()
        with app.app_context():
            cafes = db.session.execute(db.select(Cafes).where(Cafes.Location == location)).scalars().all()
            if len(cafes) == 0:
                flash("There is no cafe at this location")
                return redirect(url_for('search'))
            return render_template('cafes.html', cafes=cafes)
    return render_template('search.html')

@app.route('/delete/<int:id>')
def delete(id):
    with app.app_context():
        cafe_to_delete = db.session.execute(db.select(Cafes).where(Cafes.id == id)).scalar()
        db.session.delete(cafe_to_delete)
        db.session.commit()
        return redirect(url_for('cafes'))

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    with app.app_context():
        cafe = db.session.execute(db.select(Cafes).where(Cafes.id == id)).scalar()
        form = CafeForm(cafe=cafe.Cafe,
                        location_url=cafe.Location_URL,
                        image=cafe.Image_URL,
                        location=cafe.Location,
                        wifi=cafe.Wifi,
                        power=cafe.Power,
                        call=cafe.Call,
                        seats=cafe.Seats,
                        coffee_price=cafe.Coffee_Price)
        if form.validate_on_submit():
            cafe.Cafe=form.cafe.data.capitalize()
            cafe.Location_URL=form.location_url.data
            cafe.Image_URL=form.image.data
            cafe.Location=form.location.data
            cafe.Wifi= form.wifi.data
            cafe.Call= form.call.data
            cafe.Power = form.power.data
            cafe.Seats = form.seats.data
            cafe.Coffee_Price = form.coffee_price.data
            db.session.commit()
            return redirect(url_for('cafes'))
    return render_template('add.html', form=form)
    
if __name__ == '__main__':
    app.run(debug=True)
