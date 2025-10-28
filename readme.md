🪄 Here’s a Complete README.md for Project


# 🎬 Movie Ticket Booking System (Python + MySQL)

This is my first Python project built after learning **Python and SQL** for 2 months.  
It’s a simple console-based **Movie Ticket Booking System** that allows users to view movies, check showtimes, book seats, and cancel bookings — all connected to a **MySQL database**.

---

## 🚀 Features

- 🎥 **View Movies** – See all available movies with name, language, and price.  
- 🕒 **View Showtimes** – Check show timings for a selected movie.  
- 💺 **Book Tickets** – Book one or multiple seats for any movie show.  
- ❌ **Cancel Tickets** – Cancel a booked seat easily.  
- 🔒 **User Login System** – Register and log in before booking or canceling.  
- 💰 **Dynamic Pricing** – Ticket price changes for weekends.  
- 📊 **Seat Availability** – Shows how many seats are booked or available per show.  
- 🧩 **Database Integration** – Uses MySQL for storing all data.  
- ⚙️ **Environment Variables** – Database credentials are securely stored in a `.env` file.

---

## 🗂️ Project Structure



movie-ticket-booking/
│
├── .env # Environment variables (DB credentials)
├── create_tables.py # Creates all database tables and inserts sample data
├── db_connection.py # Connects Python to MySQL database
├── movie_tic_booking.py # Main program (run this to use the system)
└── README.md # Project documentation (this file)


---

## 🧰 Technologies Used

- **Python 3.x**
- **MySQL Database**
- **mysql-connector-python** (for database connection)
- **python-dotenv** (to load `.env` variables)

---

## ⚙️ Setup Instructions

Follow these steps to set up and run the project on your system:

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/movie-ticket-booking.git
cd movie-ticket-booking

2️⃣ Install dependencies

Make sure Python is installed. Then install required libraries:

pip install mysql-connector-python python-dotenv

3️⃣ Set up your .env file

Create a file named .env in the project folder and add your database details:

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=movie_booking_db

4️⃣ Run the database setup script

This will create all tables and insert sample data automatically:

python create_tables.py

5️⃣ Run the main program

Start the ticket booking system:

python movie_tic_booking.py

🧠 How It Works

Database Connection
The program connects to MySQL using credentials from .env.

Table Creation
The create_tables.py script sets up all tables:

users – stores login details

movies – stores movie info

showtime – stores show timings

seats – seat details for each show

booking – stores user bookings

Main Program (movie_tic_booking.py)

Displays a menu for users:
1️⃣ Register
2️⃣ Login
3️⃣ View Movies
4️⃣ View Showtimes
5️⃣ Book Tickets
6️⃣ Cancel Ticket
7️⃣ Exit

After login, users can book multiple seats and view total price.

Prices increase automatically for weekend shows.

Data Storage
Every booking or cancellation updates the MySQL tables in real-time.

💾 Example Database Entries
Movies Table
ID	Movie Name	Language	Price
1	Kantara	Kannada	200
2	Vikram	Tamil	150
3	RRR	Telugu	100
Showtimes Table
Show ID	Movie ID	Time	Total Seats
14	2	10:00 AM	60
15	2	1:00 PM	60
🧑‍💻 Example Usage
--------- Movie Ticket Booking System ---------
1. Register
2. Login
3. View Movies
4. View Showtimes
5. Book Tickets
6. Cancel Ticket
7. Exit


Sample Flow:

> 1  → Register new user
> 2  → Login
> 3  → View movies
> 5  → Book multiple seats (A1, A2, A3)
✅ Ticket booked successfully!

🧾 Future Improvements

Add GUI (Tkinter or Flask web app)

Email ticket confirmation

Payment system integration

Admin dashboard for adding movies and showtimes

🧡 About This Project

This project helped me understand:

How Python connects to databases (MySQL)

How SQL tables and relationships work

How to use environment variables securely

How to build a complete CRUD-based console application

It’s my first end-to-end project built from scratch.
I plan to improve it step by step as I learn more.