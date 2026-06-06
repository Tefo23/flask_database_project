from flask import Flask, render_template, request, redirect, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# DATABASE CONFIGURATION
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///teemusic.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# =========================
# DATABASE MODELS
# =========================

# CONTACT MODEL
class ContactMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    message = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f'<ContactMessage {self.name}>'

# SERVICE MODEL
class Service(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    image_url = db.Column(db.Text, nullable=False)
def __repr__(self):
        return f'<Service {self.title}>'
		
# Events MODEL
class Events(db.Model):
	id = db.Column(db.Integer, primary_key=True)
	title = db.Column(db.String(100), nullable=False)
	date = db.Column(db.Text, nullable=False)
	location = db.Column(db.Text, nullable=False)
	link_url = db.Column(db.Text, nullable=False)
def __repr__(self):
        return f'<Events {self.title}>'
		
# SERVICE MODEL
class Artists(db.Model):
	id = db.Column(db.Integer, primary_key=True)
	name = db.Column(db.String(100), nullable=False)
	genre = db.Column(db.Text, nullable=False)
	current_album = db.Column(db.Text, nullable=False)
	picture = db.Column(db.Text, nullable=False)
def __repr__(self):
        return f'<Artists {self.name}>'

class NewsletterSubscriber(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    def __repr__(self):
        return f'<NewsletterSubscriber {self.email}>'

class Booking(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        nullable=False
    )

    session_type = db.Column(
        db.String(100),
        nullable=False
    )

    def __repr__(self):
        return f'<Booking {self.name}>'

# =========================
# ROUTES
# =========================

@app.route("/")
def home():
    return render_template(
        "index.html",
        title="Welcome to TeeMusic Recording Studio",current_page="home"
    )

@app.route("/about")
def about():
    return render_template(
        "about.html",
        title="About | TeeMusic Recording Studio",current_page="about"
    )

@app.route("/services")
def services():

    services_data = Service.query.all()

    return render_template(
        "services.html",
        title="Services | TeeMusic Recording Studio",
        services=services_data, current_page="services"
    )

@app.route("/artists")
def artists():
    artists_data = Artists.query.all()
	
    return render_template(
        "artists.html",
        title="Artists | TeeMusic Recording Studio",
        artists_list=artists_data, current_page="artists"
    )
	
@app.route("/events")
def events():
    events_data = Events.query.all()
	
    return render_template(
        "events.html",
        title="Events | TeeMusic Recording Studio",
        events_list=events_data, current_page="events"
    )


@app.route("/bookings", methods=["GET"])
def bookings():

    bookings_data = Booking.query.all()

    return render_template(
        "bookings.html",
        title="Bookings | TeeMusic Recording Studio",
        current_page="bookings",
        bookings=bookings_data
    )

@app.route("/subscribe", methods=["POST"])
def subscribe():

    email = request.form.get("email", "").strip()

    # VALIDATION

    if email == "":
        return jsonify({
            "status": "error",
            "message": "Email is required."
        })

    if "@" not in email:
        return jsonify({
            "status": "error",
            "message": "Invalid email address."
        })

    # CHECK DUPLICATES
    existing_email = NewsletterSubscriber.query.filter_by(
        email=email
    ).first()

    if existing_email:

        return jsonify({
            "status": "error",
            "message": "Email already subscribed."
        })

    # SAVE SUBSCRIBER
    subscriber = NewsletterSubscriber(
        email=email
    )

    db.session.add(subscriber)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Successfully subscribed!"
    })

@app.route("/submit-booking", methods=["POST"])
def submit_booking():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    session_type = request.form.get("session_type", "").strip()

    # VALIDATION

    if len(name) < 2:

        return jsonify({
            "status": "error",
            "message": "Name must be at least 2 characters."
        })

    if "@" not in email:

        return jsonify({
            "status": "error",
            "message": "Please enter a valid email address."
        })

    if session_type == "":

        return jsonify({
            "status": "error",
            "message": "Please select a session type."
        })

    # PREVENT DUPLICATES
    existing_booking = Booking.query.filter_by(
        email=email,
        session_type=session_type
    ).first()

    if existing_booking:

        return jsonify({
            "status": "error",
            "message": "Booking already exists for this session."
        })

    # SAVE BOOKING
    booking = Booking(
        name=name,
        email=email,
        session_type=session_type
    )

    db.session.add(booking)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Booking submitted successfully!"
    })

@app.route("/delete-booking/<int:id>", methods=["POST"])
def delete_booking(id):

    booking = Booking.query.get(id)

    if booking:

        db.session.delete(booking)
        db.session.commit()

        return jsonify({
            "status": "success",
            "message": "Booking deleted successfully."
        })

    return jsonify({
        "status": "error",
        "message": "Booking not found."
    })
# =========================
# CREATE DATABASE TABLES
# =========================

with app.app_context():

    db.create_all()

    # =========================
    # SERVICES
    # =========================
    if Service.query.count() == 0:

        service1 = Service(
            title="Music Recording",
            description="Professional vocal and instrument recording services.",
            image_url="images/banner.jpg"
        )

        service2 = Service(
            title="Mixing & Mastering",
            description="High-quality audio mixing and mastering for all genres.",
            image_url="images/banner2.jpg"
        )

        service3 = Service(
            title="Beat Production",
            description="Custom beats and instrumentals for artists and creators.",
            image_url="images/banner3.jpeg"
        )

        db.session.add_all([service1, service2, service3]) 
	# =========================
    # SERVICES
    # =========================
    if Events.query.count() == 0:

        event1 = Events(
            title="House Music Festival",
            date="22 August 2026",
			location="Spain, Madrid, Ocean Park",
            link_url="https://www.webtickets.co.za/v2/"
        )

        event2 = Events(
            title="HipHop Show",
            date="12th September 2026",
			location="UK, London, Royal Arina",
            link_url="https://www.webtickets.co.za/v2/"
        )

        event3 = Events(
            title="Beach Party",
            date="30 November 2026",
			location="USA, Miami, Trump Tower",
            link_url="https://www.webtickets.co.za/v2/"
        )

        db.session.add_all([event1, event2, event3])

    # =========================
    # ARTISTS
    # =========================
    if Artists.query.count() == 0:

        artist1 = Artists(
            name="Bob Marley",
            genre="Reggae",
            current_album="Rasta Man",
            picture="images/artists/artist1.jpg"
        )

        artist2 = Artists(
            name="Jay Z",
            genre="Hip Hop/Rap",
            current_album="Blueprint",
            picture="images/artists/artist2.jpg"
        )

        artist3 = Artists(
            name="Kid Rock",
            genre="Rock Pop",
            current_album="Taxes",
            picture="images/artists/artist3.jpg"
        )

        artist4 = Artists(
            name="Beyonce",
            genre="RNB",
            current_album="Lemonade",
            picture="images/artists/artist4.jpg"
        )

        db.session.add_all([artist1, artist2, artist3, artist4])

    db.session.commit()
    print("Database inserted successfully!")

# =========================
# RUN APPLICATION
# =========================

if __name__ == "__main__":
    app.run(debug=True)
