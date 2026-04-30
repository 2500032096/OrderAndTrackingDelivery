import uuid
from datetime import datetime


# ==========================
# Order Class
# ==========================

class Order:

    valid_status = ["Placed", "Packed", "Shipped",
                    "Out for Delivery", "Delivered", "Cancelled"]

    def __init__(self, customer, product, quantity, price, category):
        self.order_id = str(uuid.uuid4())[:8]
        self.customer = customer
        self.product = product
        self.quantity = quantity
        self.price = price
        self.category = category
        self.status = "Placed"
        self.created_at = datetime.now().strftime("%d-%b-%Y %H:%M")

    def calculate_total(self):
        return self.quantity * self.price

    def update_status(self, new_status):
        if new_status in Order.valid_status:
            self.status = new_status
            return True
        return False

    def display(self):
        print("-----------------------------------")
        print("Order ID:", self.order_id)
        print("Customer:", self.customer)
        print("Product:", self.product)
        print("Quantity:", self.quantity)
        print("Price:", self.price)
        print("Category:", self.category)
        print("Status:", self.status)
        print("Total:", self.calculate_total())
        print("Date:", self.created_at)
        print("-----------------------------------")


# ==========================
# Main Program
# ==========================

orders = []   # Stored only in memory


def place_order():
    try:
        customer = input("Customer Name: ")
        product = input("Product Name: ")

        quantity = int(input("Quantity: "))
        price = float(input("Price per unit: "))

        category = input("Category: ")

        if quantity <= 0 or price <= 0:
            print("Quantity and price must be positive.")
            return

        order = Order(customer, product, quantity, price, category)
        orders.append(order)

        print("\nOrder Placed Successfully!")
        print("Order ID:", order.order_id)
        print("Total Amount:", order.calculate_total())

    except:
        print("Invalid input. Please enter correct values.")


def view_orders():
    if len(orders) == 0:
        print("No orders found.")
        return

    for order in orders:
        order.display()


def update_status():
    order_id = input("Enter Order ID: ")

    for order in orders:
        if order.order_id == order_id:
            print("Valid Status Options:")
            print(Order.valid_status)

            new_status = input("Enter new status: ")

            if order.update_status(new_status):
                print("Status updated successfully!")
            else:
                print("Invalid status.")
            return

    print("Order not found.")


def analytics():
    if len(orders) == 0:
        print("No orders available.")
        return

    total_revenue = 0
    category_revenue = {}

    for order in orders:
        total = order.calculate_total()
        total_revenue += total

        if order.category in category_revenue:
            category_revenue[order.category] += total
        else:
            category_revenue[order.category] = total

    average = total_revenue / len(orders)

    print("\n===== ANALYTICS =====")
    print("Total Revenue:", total_revenue)
    print("Average Order Value:", average)

    print("\nRevenue by Category:")
    for cat in category_revenue:
        print(cat, ":", category_revenue[cat])


def main_menu():
    while True:
        print("\n===== ONLINE ORDER SYSTEM =====")
        print("1. Place Order")
        print("2. View Orders")
        print("3. Update Order Status")
        print("4. Analytics")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            place_order()
        elif choice == "2":
            view_orders()
        elif choice == "3":
            update_status()
        elif choice == "4":
            analytics()
        elif choice == "5":
            print("Exiting system...")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main_menu()