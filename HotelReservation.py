from abc import ABC, abstractmethod

class BookableItem(ABC):
    def __init__(self, item_id, name, base_price):
        self._item_id = item_id
        self._name = name
        self.base_price = base_price

    @property
    def base_price(self):
        return self._base_price

    @base_price.setter
    def base_price(self, value):
        if value < 0:
            raise ValueError("Base price cannot be negative.")
        self._base_price = value
        
    @property
    def item_id(self):
        return self._item_id

    @property
    def name(self):
        return self._name

    @abstractmethod
    def calculate_item_cost(self):
        pass

    @abstractmethod
    def display_details(self):
        pass

class HotelRoom(BookableItem):
    def __init__(self, item_id, name, base_price, bed_size):
        super().__init__(item_id, name, base_price)
        self.bed_size = bed_size
        
    def calculate_item_cost(self):
        return self.base_price * 1.15

    def display_details(self):
        return f"Room [{self.item_id}]: {self.name} | Bed: {self.bed_size} | Base Rate: ${self.base_price:.2f}"

class SpaService(BookableItem):
    def __init__(self, item_id, name, base_price, duration_minutes):
        super().__init__(item_id, name, base_price)
        self.duration_minutes = duration_minutes

    def calculate_item_cost(self):
        return self.base_price * 1.20

    def display_details(self):
        return f"Spa  [{self.item_id}]: {self.name} | Duration: {self.duration_minutes} mins | Base Rate: ${self.base_price:.2f}"

class CustomerReservation:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)
        print(f"✅ Added {item.name} to your reservation.")

    def display_reservation(self):
        print("\n--- Current Reservation ---")
        if not self.items:
            print("No items in reservation.")
            return
        for item in self.items:
            print(item.display_details())
        print("---------------------------")

    def print_final_folio(self):
        print("\n" + "="*40)
        print("          FINAL HOTEL FOLIO          ")
        print("="*40)
        if not self.items:
            print("No charges.")
            print("="*40 + "\n")
            return
            
        total_cost = 0
        for item in self.items:
            item_total = item.calculate_item_cost()
            total_cost += item_total
            print(f"{item.name:<25} ${item_total:>10.2f}")
        
        print("-" * 40)
        print(f"{'TOTAL DUE:':<25} ${total_cost:>10.2f}")
        print("="*40)
        print("Thank you for your stay!\n")

def main():
    inventory = [
        HotelRoom(item_id="R101", name="Standard Room", base_price=100.0, bed_size="Queen"),
        HotelRoom(item_id="R201", name="Deluxe Suite", base_price=250.0, bed_size="King"),
        SpaService(item_id="S001", name="Relaxation Massage", base_price=80.0, duration_minutes=60),
        SpaService(item_id="S002", name="Facial Treatment", base_price=50.0, duration_minutes=30)
    ]
    
    reservation = CustomerReservation()
    
    while True:
        print("\n--- Hotel Management Menu ---")
        print("[1] View Hotel Offerings")
        print("[2] Add to Reservation")
        print("[3] View Current Reservation")
        print("[4] Print Final Bill & Checkout")
        print("[5] Exit")
        
        try:
            choice = input("Enter your choice (1-5): ").strip()
            
            if choice == '1':
                print("\n--- Available Offerings ---")
                for item in inventory:
                    print(item.display_details())
                    
            elif choice == '2':
                item_input = input("Enter the ID of the item to add (e.g., R101): ").strip().upper()
                found = False
                for item in inventory:
                    if item.item_id == item_input:
                        reservation.add_item(item)
                        found = True
                        break
                if not found:
                    print("❌ Error: Invalid Item ID. Please try again.")
                    
            elif choice == '3':
                reservation.display_reservation()
                
            elif choice == '4':
                reservation.print_final_folio()
                print("Checking out... Have a great day!")
                reservation = CustomerReservation()
                
            elif choice == '5':
                print("Exiting the system gracefully. Goodbye!")
                break
                
            else:
                print("❌ Error: Invalid input. Please enter a number between 1 and 5.")
                
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
