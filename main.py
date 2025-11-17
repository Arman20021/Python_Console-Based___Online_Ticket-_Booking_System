class Bus:
    def __init__(self, number, route, total_seats):
        self.number = number
        self.route = route
        self.total_seats = total_seats
        self.booked_seats = 0

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def book_seat(self):
        if self.available_seats() > 0:
            self.booked_seats += 1
            return True
        return False


class Passenger:
    def __init__(self, name, phone, bus):
        self.name = name
        self.phone = phone
        self.bus = bus


class Admin:
    def __init__(self):
        self.username = "admin"
        self.password = "1234"

    def login(self):
        user = input("Enter admin username: ")
        pwd = input("Enter admin password: ")
        return user == self.username and pwd == self.password


class BusSystem:
    def __init__(self):
        self.buses = []
        self.passengers = []
        self.admin_logged_in = False

    # -------- Admin Features ----------
    def add_bus(self):
        if not self.admin_logged_in:
            print("⚠ You must login as Admin first!")
            return

        number = input("Enter Bus Number: ")
        route = input("Enter Bus Route: ")
        seats = int(input("Enter Total Seats: "))

        bus = Bus(number, route, seats)
        self.buses.append(bus)

        print("✔ Bus added successfully!")

    def view_buses_admin(self):
        if not self.admin_logged_in:
            print("⚠ Admin login required!")
            return
        self.show_buses()

    # -------- User Features ----------
    def show_buses(self):
        if not self.buses:
            print("No buses available.")
            return

        print("\n----- Available Buses -----")
        for bus in self.buses:
            print(f"Bus No: {bus.number} | Route: {bus.route} | "
                  f"Available Seats: {bus.available_seats()}")
        print("--------------------------------\n")

    def book_ticket(self):
        bus_no = input("Enter Bus Number: ")
        bus = None

        for b in self.buses:
            if b.number == bus_no:
                bus = b
                break

        if bus is None:
            print("❌ Bus not found!")
            return

        if bus.available_seats() == 0:
            print("❌ No seats available on this bus!")
            return

        name = input("Enter Your Name: ")
        phone = input("Enter Phone Number: ")

        if bus.book_seat():
            p = Passenger(name, phone, bus)
            self.passengers.append(p)
            print("🎉 Ticket Booked Successfully!")
            print(f"Fare: ৳500")
        else:
            print("❌ Booking failed!")

    # -------- Menu Handlers ----------
    def admin_menu(self):
        while True:
            print("\n----- Admin Menu -----")
            print("1. Add Bus")
            print("2. View All Buses")
            print("3. Logout")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_bus()
            elif choice == "2":
                self.view_buses_admin()
            elif choice == "3":
                self.admin_logged_in = False
                print("🔓 Logged out successfully!")
                break
            else:
                print("❌ Invalid choice!")

    def main_menu(self):
        admin = Admin()

        while True:
            print("\n----- Main Menu -----")
            print("1. Admin Login")
            print("2. Book Ticket")
            print("3. View Buses")
            print("4. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                if admin.login():
                    print("✔ Admin Login Successful!")
                    self.admin_logged_in = True
                    self.admin_menu()
                else:
                    print("❌ Incorrect credentials!")

            elif choice == "2":
                self.book_ticket()

            elif choice == "3":
                self.show_buses()

            elif choice == "4":
                print("👋 Exiting system. Goodbye!")
                break

            else:
                print("❌ Invalid option! Try again.")


# -------- Run System --------
system = BusSystem()
system.main_menu()
