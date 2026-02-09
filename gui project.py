from tkinter import *
import mysql.connector
import tkinter.messagebox

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="8608509103",
    database="cinimas"
)

cur = db.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS pyth (name VARCHAR(50), pasw INT)")
cur.execute("INSERT IGNORE INTO pyth (name, pasw) VALUES ('arafath', 305)")
cur.execute("INSERT IGNORE INTO pyth (name, pasw) VALUES ('bala', 1234)")
db.commit()

a = Tk()
a.title("Cinema")
a.geometry("500x500")

selected_movie = StringVar()
selected_theatre = StringVar()
selected_time = StringVar()
selected_seats = IntVar(value=1)
ticket_price = 150

def register(name, passw, cpassw):
    username = name.get().strip()
    password = passw.get().strip()
    confirm = cpassw.get().strip()

    if not username or not password or not confirm:
        tkinter.messagebox.showinfo('Register', "All fields are required")
        return

    if password != confirm:
        tkinter.messagebox.showinfo('Register', "Passwords do not match")
        return

    cur.execute("SELECT * FROM pyth WHERE name = %s", (username,))
    if cur.fetchone():
        tkinter.messagebox.showinfo('Register', "Username already exists")
    else:
        cur.execute("INSERT INTO pyth (name, pasw) VALUES (%s, %s)", (username, password))
        db.commit()
        tkinter.messagebox.showinfo('Register', "Successfully registered!")
        movie_booking()

def create_user():
    u_create = Toplevel(a)
    u_create.title("Register New User")
    u_create.geometry("400x400")

    name = StringVar()
    passw = StringVar()
    cpassw = StringVar()
    
    Label(u_create, text="Name").grid(row=0, column=0, pady=10)
    Label(u_create, text="Password").grid(row=1, column=0, pady=10)
    Label(u_create, text="Confirm Password").grid(row=2, column=0, pady=10)
    Entry(u_create, textvariable=name).grid(row=0, column=1)
    Entry(u_create, textvariable=passw).grid(row=1, column=1)
    Entry(u_create, show="*", textvariable=cpassw).grid(row=2, column=1)

    Button(u_create, text="Submit",bg="light blue", command=lambda: register(name, passw, cpassw)).grid(row=3, column=1, pady=20)

def main_page(name, passw):
    username = name.get().strip()
    password = passw.get().strip()
    cur.execute("SELECT * FROM pyth WHERE name = %s AND pasw = %s", (username, password))
    result = cur.fetchone()
    if result:
        tkinter.messagebox.showinfo("Login", f"Welcome {username}! Login successful.")
        movie_booking()
    else:
        tkinter.messagebox.showerror("Login", "Invalid credentials.")

def login():
    q = Toplevel(a)
    q.title("Login")
    q.geometry("400x300")

    name = StringVar()
    passw = StringVar()

    Label(q, text="Name").grid(row=0, column=0, pady=10)
    Label(q, text="Password").grid(row=1, column=0, pady=10)
    Entry(q, textvariable=name).grid(row=0, column=1)
    Entry(q, show="*", textvariable=passw).grid(row=1, column=1)

    Button(q, text="Submit",bg="light blue",font=("Arial", 14), command=lambda: main_page(name, passw)).grid(row=2, column=1, pady=20)

def movie_booking():
    booking = Toplevel(a)
    booking.title("Book Tickets")
    booking.geometry("500x500")
    Label(booking, text=" Book Your Movie", font=("Arial", 22, "bold")).pack(pady=20)

    Label(booking, text="Select Movie:", font=("Arial", 15)).pack()
    movies = ["Leo", "KGF", "KISS"]
    movie_menu = OptionMenu(booking, selected_movie, *movies)
    movie_menu.config(width=20, font=("Arial", 12))
    movie_menu.pack(pady=10)

    Label(booking, text="Select Theatre:", font=("Arial", 15)).pack()
    theatres = ["PVR", "Miraj Cinemas", "Jazz Cinemas LUXE"]
    theatre_menu = OptionMenu(booking, selected_theatre, *theatres)
    theatre_menu.config(width=20, font=("Arial", 12))
    theatre_menu.pack(pady=10)

    Label(booking, text="Select Show Time:", font=("Arial", 15)).pack()
    times = ["10:00 AM", "1:00 PM", "4:00 PM"]
    time_menu = OptionMenu(booking, selected_time, *times)
    time_menu.config(width=20, font=("Arial", 12))
    time_menu.pack(pady=10)
    Button(booking,text="seat selection",bg="light blue",font=("Arial", 14),command=lambda:movie_seats()).pack()

def movie_seats():
    seat_window = Toplevel(a)
    seat_window.title("Select Seats")
    seat_window.geometry("500x500")
    Label(seat_window, text="Select Your Seats", font=("Arial", 20)).pack(pady=20)

    rows = ['A', 'B', 'C', 'D']
    cols = range(1, 6) 
    seat_buttons = {}
    selected = set()

    def toggle_seat(seat):
        if seat in selected:
            selected.remove(seat)
            seat_buttons[seat]
        else:
            selected.add(seat)
            seat_buttons[seat].config(bg="green")

        total = len(selected) * ticket_price
        total_label.config(text=f"Total: ₹{total}")

    frame = Frame(seat_window)
    frame.pack(pady=20)

    for i, r in enumerate(rows):
        for j in cols:
            seat = f"{r}{j}"
            btn = Button(frame, text=seat, width=5, height=2,
                         command=lambda s=seat: toggle_seat(s))
            btn.grid(row=i, column=j, padx=5, pady=5)
            seat_buttons[seat] = btn


    total_label = Label(seat_window, text="Total: ₹0", font=("Arial", 15))
    total_label.pack(pady=10)

    def confirm_booking():
        seat_window.destroy()
        if not selected:
            tkinter.messagebox.showwarning("No Seat", "Please select at least one seat.")
            return
        total = len(selected) * ticket_price
        seats = ", ".join(sorted(selected))
        msg = (f"Movie: {selected_movie.get()}\n"
               f"Seats: {seats}\n"
               f"Total Price: ₹{total}")
        tkinter.messagebox.showinfo("Booking Confirmed", msg)
        payment()

    Button(seat_window, text="Confirm Booking",bg="light blue", font=("Arial", 15),command=confirm_booking).pack(pady=10)

def payment():
    payment = Toplevel(a)
    payment.title("Payment Details")
    payment.geometry("400x300")
    Label(payment, text="Select your payment method", font=("Arial", 16)).place(x=40, y=30)
    c = IntVar()
    Radiobutton(payment, text="UPI", variable=c, value=1, font=("Arial", 14)).place(x=140, y=80)
    Radiobutton(payment, text="Debit Card", variable=c, value=2, font=("Arial", 14)).place(x=140, y=120)
    Radiobutton(payment, text="Credit Card", variable=c, value=3, font=("Arial", 14)).place(x=140, y=160)
    Button(payment, text="Submit",bg="light blue", command=detail, font=("Arial", 14)).place(x=160, y=220)

def detail():
    detail=Toplevel(a)
    detail.title("payment details")
    detail.geometry("400x200")
    Label(detail, text=f"Payment successful using ", font=("Arial", 16)).pack(pady=30)
    Label(detail, text="Thanks for booking with us!", font=("Arial", 16)).pack(pady=20)
    Button(detail, text="Close",bg="light blue", command=detail.destroy, font=("Arial", 14)).pack(pady=10)
    
Label(a, text="Welcome to Cinema", font=("Arial", 20)).place(x=130, y=50)
Button(a, text="Login", command=login, font=("Arial", 15)).place(x=200, y=150)
Button(a, text="Register", command=create_user, font=("Arial", 15)).place(x=200, y=250)

a.mainloop()