# Interactive Smart Hotel Booking System

This is a terminal-based hotel management application built in Python. It allows front-desk users to view hotel offerings, add them to a customer's reservation, and generate a final checkout folio with calculated taxes and gratuities.
## Project Demonstration

To see the system in action, watch the video walk-through below covering the reservation workflow, error handling, and the final folio generation.

> **[Watch the Project Demo Video](https://youtu.be/qoVuowFJnqo)**

## Features

1. **View Offerings:** Displays a list of available hotel rooms and spa services.
2. **Add to Reservation:** Users can add items to the current reservation by typing their unique Item ID.
3. **View Current Reservation:** Shows all the currently booked items and their base rates.
4. **Print Final Folio:** Generates a detailed final bill, automatically applying a 15% city tax to hotel rooms and a 20% staff gratuity to spa services.
5. **Robust Error Handling:** Validates user inputs and prevents the application from crashing on invalid commands.

## How to Run the Program

1. Ensure you have Python 3 installed on your system.
2. Open your terminal or command prompt.
3. Navigate to the directory containing the project files.
4. Run the script using the following command:
   ```bash
   python HotelReservation.py
   ```
5. Follow the on-screen menu prompts to interact with the system.

## Structural Implementation Highlights

- **The Blueprint (Abstraction):** The `BookableItem` class serves as an abstract base class template, enforcing the implementation of `calculate_item_cost()` and `display_details()` across all specific item types.
- **Specialization (Inheritance):** `HotelRoom` and `SpaService` inherit from `BookableItem`, adopting its core traits while adding their own specific attributes like `bed_size` and `duration_minutes`.
- **Data Protection (Encapsulation):** Sensitive data like `base_price` is protected using Python `@property` decorators and setters that strictly prevent invalid assignments like negative prices.
- **Smart Behavior (Polymorphism):** The `CustomerReservation` class iterates over any `BookableItem` and seamlessly calls `calculate_item_cost()`. The individual items polymorphically calculate their own final totals by applying their specific taxes or gratuities.
