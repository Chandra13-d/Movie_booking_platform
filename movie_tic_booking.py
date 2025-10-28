from db_connection import get_db_connection
import datetime


conn = get_db_connection()
chandu = conn.cursor()



def view_movies(chandu):
    chandu.execute('SELECT * FROM MOVIES')
    for movies in chandu.fetchall():
        print(f'{movies[0]}- {movies[1]} ({movies[2]}) | ticket price: rs {movies[3]}')
        print("-----------------------------------\n")

def view_showtime(chandu, movie_id):
    chandu.execute('SELECT SHOW_ID, SHOW_TIME FROM SHOWTIME WHERE MOVIE_ID = %s', (movie_id,))
    for showtime in chandu.fetchall():
        print(f'show id: {showtime[0]} | time: {showtime[1]}')

# Choose movie → choose showtime → view available seats → select seat → mark as booked → save booking.
def book_ticket(chandu, conn):
    view_movies(chandu)
    movie_id = int(input('enter movie id to book: '))
    view_showtime(chandu, movie_id)
    show_id = int(input('enter show id: '))

    #show available seats
    chandu.execute('SELECT SEAT_ROW, SEAT_NUMBER FROM SEATS WHERE SHOW_ID = %s AND IS_BOOKED = FALSE', (show_id,))
    available = chandu.fetchall()
    print(f'available seats = {available}')

    seat_row = input('enter seat row A-D: ').upper()
    seat_number = int(input('enter seat number 1-15: '))
    user_name = input('enter your name: ')
    
    #get price
    chandu.execute('select price from movies where movie_id = %s', (movie_id,))
    price = chandu.fetchone()[0]

    #book seat
    chandu.execute(""" 
                   update seats set is_booked = TRUE, booked_by = %s
                   where show_id = %s and seat_row = %s and seat_number = %s
                   """, (user_name, show_id, seat_row, seat_number))
    
    chandu.execute("""insert into booking (user_name, movie_id, show_id, seat_row, seat_number, total_price) values 
                   (%s, %s, %s, %s, %s, %s)""",
                   (user_name, movie_id, show_id, seat_row, seat_number, price))
    
    conn.commit()
    print(f'ticket booked successfully for {user_name}. price: rs{price}')
    print("\n----- Booking Details -----")
    print(f"Name: {user_name}")
    print(f"Movie ID: {movie_id}")
    print(f"Show ID: {show_id}")
    print(f"Seat: {seat_row}{seat_number}")
    print(f"Price: ₹{price}")
    print("----------------------------\n")

def cancel_ticket(chandu, conn):
    booking_id = int(input('Enter your booking id to cancel: '))

    chandu.execute("""
        SELECT b.booking_id, b.user_name, m.movie_name, 
               s.show_id, s.show_time, 
               b.seat_row, b.seat_number, b.total_price
        FROM booking b
        JOIN movies m ON b.movie_id = m.movie_id
        JOIN showtime s ON b.show_id = s.show_id
        WHERE b.booking_id = %s
    """, (booking_id,))
    booking = chandu.fetchone()

    if booking:
        print("\n----- Booking Details -----")
        print(f"Booking ID : {booking[0]}")
        print(f"Name       : {booking[1]}")
        print(f"Movie      : {booking[2]}")
        print(f"Show ID    : {booking[3]}")
        print(f"Show Time  : {booking[4]}")
        print(f"Seat       : {booking[5]}{booking[6]}")
        print(f"Price      : ₹{booking[7]}")
        print("----------------------------\n")

        confirm = input("Do you really want to cancel this ticket? (y/n): ").lower()
        if confirm == 'y':
            show_id = booking[3]      # ✅ numeric show_id
            seat_row = booking[5]
            seat_number = booking[6]

            chandu.execute("""
                UPDATE seats 
                SET is_booked = FALSE, booked_by = NULL 
                WHERE show_id = %s AND seat_row = %s AND seat_number = %s
            """, (show_id, seat_row, seat_number))

            chandu.execute("DELETE FROM booking WHERE booking_id = %s", (booking_id,))
            conn.commit()
            print("✅ Ticket Cancelled Successfully!")
        else:
            print("❌ Cancellation aborted by user.")
    else:
        print("⚠️ No Booking Found!")


def main_menu():
    print("""
          ---------Movie Ticket Booking System---------
          1. view movies
          2. view showtime
          3. book tickets
          4. cancel ticket
          5. exit
          """)

while True:
    try:
        main_menu()
        choice = int(input('enter your choice: '))
    except ValueError:
        print('enter valid number!')
        continue

    if choice == 1:
        view_movies(chandu)
    elif choice == 2:
        movie_id = int(input('enter movie_id: '))
        view_showtime(chandu, movie_id)
    elif choice == 3:
        book_ticket(chandu, conn)
    elif choice == 4:
        cancel_ticket(chandu, conn)
    elif choice == 5:
        print('## thank you for using our booking system ##')
        break
    else:
        print('invalid choice')