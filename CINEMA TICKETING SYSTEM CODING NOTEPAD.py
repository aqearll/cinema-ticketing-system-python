file1=open("CINEMA TICKETING SYSTEM.txt","w") # Open a file  to save booking details

import random # Generates random numbers (used for booking ID)

def book_ticket(): # Ask user to enter their name for booking
    while True:
        name = input("Enter your full name (min 5 characters): ").lower() # Input and format name
        if len(name) < 5: #Name validation : must contain 5 or more characters
            print("Please try again .Name must be at least 5 characters long.") # Error message for invalid name
        else:
            return name

def date():

    user_date = input("Enter your date (dd-mm-yyyy): ") # User inputs the data in the required format
    return user_date # Return the data for use in booking details


def display_movies (): # Display a list of available movies

    print ("AVAILABLE MOVIES") #Display heading
    movies=[
        "1.Perayaan Mati Rasa",
        "2.Ejen Ali",
        "3.Menjelang Magrib",
        "4.Sheriff",
        "5.Project High Council",
        "6.Megan 2",
        "7. One Cent Thief",
        "8.Spiderman (No Way Home)",
        "9.Mechamato"
    ]

    for movie in movies: #Iterate through the list of movies
        print(movie) # Print each movie with its number

def select_movie(): # Allows the user to select a movie from the list

    display_movies() #Display available movies to the user
    while True:
        try:

            movie=int(input("Enter movie number: ")) # Input the movie number

            movie_list=[ # List of movie names
                "Perayaan Mati Rasa","Ejen Ali",
                "Menjelang Magrib",
                "Sheriff","Project High Council",
                "Megan 2",
                "One Cent Thief",
                "Spiderman (No Way Home)","Mechamato"
            ]

            if 1 <= movie <=9: # Validate if the selected number corresponds to a valid movie
                return movie_list[movie-1] # Return the selected movie name
            else:
                print("Invalid movie number,Please try again.") #Error for invalid selection
        except ValueError:
            print("Invalid movie number,Please enter a valid number.") # Handle non-numeric input


def price(): # Calculate the total price for tickets based on categories

    print("\nCATEGORY:")
    print("   1-Adult:RM 18") # Ticket price for adults
    print("   2-Child:RM 12") # Ticket price for children
    print("   3-OKU:RM 9") # Ticket price for OKU
    print("   4-Senior Citizen:RM 14") # Ticket price for senior citizen

    total_sum=0 # Total price to be calculated

    while True:
        try:

            category= int(input("Enter the number of category: ")) # Input ticket category

            number= int(input("Enter the number of people: ")) # Input number of ticket in that category

            #  Perform calculations based on categories
            if category== 1: #Adults category
                total_sum +=18* number

            elif category== 2: #Child category
                total_sum +=12* number

            elif category== 3: # OKU category
                total_sum +=9* number

            elif category== 4: # Senior citizen category
                total_sum +=14* number

            else: # Invalid category
                print("Try again, please enter a valid category number.")


            choice=input("Do you want to add categories? (y/n): ").lower()# Ask user if they want to add more categories

            if choice=="n": # If no , stop and return the total price
                print("The total price that you need to pay is RM ",total_sum)
                return total_sum
        except ValueError: #Handle invalid inputs
            print("Invalid input. Please enter numbers only.")

def display_hall ():
    print("AVAILABLE HALL:") # Display headings
    halls = [
        "1.Hall A",
        "2.Hall B",
        "3.Hall C",
        "4.Hall D",
        "5.Hall E",
        "6.Hall F"
    ]

    for hall in halls: # Iterate through the list of halls
        print(hall) # Print each movie with its number

def select_hall():

    display_hall()
    while True:
        try:
            hall= int(input("Select Hall (1-6): ")) # Choose hall

            hall_list=[
                "Hall A", "Hall B", "Hall C",
                "Hall D", "Hall E", "Hall F"
            ]

            if 1 <= hall <=6:
                return hall_list [hall - 1]  # Return hall
            else:
                print("Invalid hall number, please try again.")
        except ValueError:
            print("Please enter a valid number.")

def display_seats(seats):
    """
    Display the available and booked seats in a simple format.
    """
    print("\nAVAILABLE SEATS:")
    for seat in seats:
        print(seat)


def select_seat():

    seats = [
        "A01", "A02", "A03", "A04", "A05",
        "B01", "B02", "B03", "B04", "B05",
        "C01", "C02", "C03", "C04", "C05",
        "E01", "E02", "E03", "E04", "E05",
    ]  # Simplified seat names without numbering to manage availability
    booked_seats = []  # To store the selected seats

    while True:
        display_seats(seats)  # Show all available seats
        try:
            # Prompt the user to select a seat by its code ( example :A01)
            seat = input("Enter seat code to book (e.g., A01) or type 'done' to finish: ").upper()

            if seat == "DONE":  # Loop ends when user types 'done'
                break

            if seat in seats:  # Check if seat is available
                booked_seats.append(seat)  # Add to the list of booked seats
                seats.remove(seat)  # Remove it from available seats
                print(f"{seat} successfully booked.")
            elif seat in booked_seats:  # Check if seat is already booked
                print(f"{seat} is already booked. Please select another.")
            else:
                print("Invalid seat code. Please try again.")  # Seat not found in the list

        except ValueError:  # Catch invalid inputs
            print("Invalid input! Try again.")

    return booked_seats

def load_bookings(): # Loads previous bookings from the file
    with open("CINEMA TICKETING SYSTEM.txt", "r") as file:
        return [line.strip() for line in file.readlines()] # Read lines from the file and return


def save_booking(booking): # Saves a booking to the file
    with open("CINEMA TICKETING SYSTEM.txt", "a") as file: #  Open file in append mode
        file.write(f"{booking}\n") # Append the booking details to the file

def generate_booking_id(booking_id_list): # Generates a unique booking ID
    fix = "CT" # Booking id prefix
    booking_id_generate = random.randint(1, 999) # Generate a random number between 1 and 999
    booking_id = f"{fix}{booking_id_generate}" # Combine prefix and number
    booking_id_list.append(booking_id) # Add the ID to the list of IDs
    print(f"Booking Successful! Your booking id is: {booking_id}") # Display  the ID
    return booking_id # Return the ID


def search_booking_id(booking_id_list): # Lets the user search for a booking ID

        if not booking_id_list: # If no bookings exit
            print("No bookings available.")
            return

        booking_id_search = input("Enter the booking ID: ") # Input the ID to search for


        if booking_id_search in booking_id_list: # Check if the ID exits
            print(f"Booking ID {booking_id_search} found.")

        else: # If not found
            print(f"Booking ID '{booking_id_search}' not found.")
            return

def count_booking_date(booking_date): # Counts bookings for a specific date

    bookings = load_bookings() # Load bookings from file

    count=0 # Initialize booking counter

    for booking in bookings: # Iterate through each booking
        if booking_date in booking: # If the date matches
            count +=1 # Increment the counter
    return count # Return the total count


def display_menu(): # Displays the main menu to the user
    print("\n--- Cinema Ticketing System ---")
    print("1. Book a Ticket")
    print("2. Search Booking")
    print("3. Count Bookings by Date")
    print("4. Exit")


def display_output():
    booking_id_list = [] # Initialize empty booking ID list
    while True:
        display_menu() # Display the menu
        choice = input("Enter choice: ") # User selects an option


        if choice == "1": # Booking ticket
            name= book_ticket()
            selected_date = date()
            print()
            selected_movie = select_movie()
            selected_hall = select_hall()
            selected_seat = select_seat()
            total_price = price()
            print()
            booking_id= generate_booking_id(booking_id_list)
            booking_details = (
                "--------------------------\n"
                "      TICKET RECEIPT      \n"
                "--------------------------\n"
                f"Booking ID: {booking_id}\n"
                f"Name: {name}\n"
                f"Date: {selected_date}\n"
                f"Movie: {selected_movie}\n"
                f"Hall: {selected_hall}\n"
                f"Seat Numbers: {','.join(selected_seat)}\n"
                f"Total: RM {total_price}\n"
                "--------------------------\n"
            )
            print(booking_details)
            save_booking(booking_details)

        elif choice == "2":# Searching booking IDs
            search_booking_id(booking_id_list)
            print(booking_details)

        elif choice == "3": # Count bookings by date
            booking_date = input("Enter Date (dd-mm-yyyy): ")
            total_bookings = count_booking_date(booking_date)
            print(f"Total bookings on {booking_date}: {total_bookings}")


        elif choice == "4": # Exits the system
            print("Thankyou !")
            with open("CINEMA TICKETING SYSTEM.txt", "w") as file: # Clean the file before exiting
                pass
            break

display_output() # Start the program


