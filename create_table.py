import mysql.connector
import os
from dotenv import load_dotenv

def create_tables():
    # -------------------------------
    # Load environment variables
    # -------------------------------
    load_dotenv()  # reads from .env file in the same directory

    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "movie_booking_db")

    # -------------------------------
    # Connect to MySQL (without specifying database yet)
    # -------------------------------
    conn = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD
    )
    cursor = conn.cursor()

    # -------------------------------
    # Create database if it doesn’t exist
    # -------------------------------
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    print(f"✅ Database '{DB_NAME}' checked/created successfully.")

    # Switch to that database
    conn.database = DB_NAME

    # -------------------------------
    # Drop tables safely
    # -------------------------------
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
    cursor.execute("DROP TABLE IF EXISTS booking;")
    cursor.execute("DROP TABLE IF EXISTS seats;")
    cursor.execute("DROP TABLE IF EXISTS showtime;")
    cursor.execute("DROP TABLE IF EXISTS movies;")
    cursor.execute("DROP TABLE IF EXISTS users;")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")

    # -------------------------------
    # USERS TABLE
    # -------------------------------
    cursor.execute("""
        CREATE TABLE users (
            user_id INT AUTO_INCREMENT PRIMARY KEY,
            user_name VARCHAR(100) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL
        );
    """)

    # -------------------------------
    # MOVIES TABLE
    # -------------------------------
    cursor.execute("""
        CREATE TABLE movies (
            movie_id INT PRIMARY KEY,
            movie_name VARCHAR(100) NOT NULL,
            language VARCHAR(100),
            price FLOAT
        );
    """)

    # -------------------------------
    # SHOWTIME TABLE
    # -------------------------------
    cursor.execute("""
        CREATE TABLE showtime (
            show_id INT PRIMARY KEY,
            movie_id INT,
            show_time VARCHAR(20),
            total_seats INT,
            FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
        );
    """)

    # -------------------------------
    # SEATS TABLE
    # -------------------------------
    cursor.execute("""
        CREATE TABLE seats (
            seat_id INT AUTO_INCREMENT PRIMARY KEY,
            show_id INT,
            seat_row CHAR(1),
            seat_number INT,
            is_booked BOOLEAN DEFAULT FALSE,
            booked_by VARCHAR(100),
            FOREIGN KEY (show_id) REFERENCES showtime(show_id)
        );
    """)

    # -------------------------------
    # BOOKING TABLE
    # -------------------------------
    cursor.execute("""
        CREATE TABLE booking (
            booking_id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT,
            user_name VARCHAR(100),
            movie_id INT,
            show_id INT,
            seat_row CHAR(1),
            seat_number INT,
            total_price FLOAT,
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            FOREIGN KEY (movie_id) REFERENCES movies(movie_id),
            FOREIGN KEY (show_id) REFERENCES showtime(show_id)
        );
    """)

    # -------------------------------
    # INSERT SAMPLE MOVIES
    # -------------------------------
    cursor.executemany("""
        INSERT INTO movies (movie_id, movie_name, language, price)
        VALUES (%s, %s, %s, %s);
    """, [
        (1, 'Kantara', 'Kannada', 200),
        (2, 'Vikram', 'Tamil', 150),
        (3, 'RRR', 'Telugu', 100),
        (4, 'Krish', 'Hindi', 250),
        (5, 'One Piece', 'English', 300)
    ])

    # -------------------------------
    # INSERT SAMPLE SHOWTIMES
    # -------------------------------
    cursor.executemany("""
        INSERT INTO showtime (show_id, movie_id, show_time, total_seats)
        VALUES (%s, %s, %s, %s);
    """, [
        (14, 2, '10:00 AM', 60),
        (15, 2, '1:00 PM', 60),
        (16, 2, '4:00 PM', 60),
        (17, 2, '7:00 PM', 60)
    ])

    # -------------------------------
    # GENERATE SEATS FOR EACH SHOW
    # -------------------------------
    rows = ['A', 'B', 'C', 'D']
    seat_numbers = range(1, 16)
    for show_id in [14, 15, 16, 17]:
        for row in rows:
            for number in seat_numbers:
                cursor.execute("""
                    INSERT INTO seats (show_id, seat_row, seat_number)
                    VALUES (%s, %s, %s);
                """, (show_id, row, number))

    conn.commit()
    print("✅ All tables created and sample data inserted successfully!")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    create_tables()
