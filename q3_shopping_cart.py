# Shopping Cart Program - Runtime Input


# ---------- Part A ----------

def add_item(item, cart=[]):
    cart.append(item)
    return cart


print("Mutable Default Argument Demo")
print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", ["bread"]))
print(add_item("eggs"))


# ---------- Part B ----------

def safe_add_item(item, cart=None):

    if cart is None:
        cart = []

    cart.append(item)

    return cart


print("\nCorrect Function Demo")
print(safe_add_item("pen"))
print(safe_add_item("book"))


# ---------- Part C ----------

# Create cart
def create_cart(owner, discount=0):

    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


# Add items
def add_to_cart(cart, name, price, qty=1):

    item = {
        "name": name,
        "price": price,
        "qty": qty
    }

    cart["items"].append(item)


# Update tuple price
def update_price(price_tuple, new_price):

    return (price_tuple[0], new_price)


# Calculate total
def calculate_total(cart):

    total = 0

    for item in cart["items"]:

        total += item["price"] * item["qty"]

    discount_amount = total * cart["discount"] / 100

    return total - discount_amount


# ---------- Runtime Input ----------

num_customers = int(input("\nEnter number of customers: "))

all_carts = []

for i in range(num_customers):

    print(f"\nCustomer {i+1} Details")

    owner = input("Enter customer name: ")
    discount = float(input("Enter discount percentage: "))

    cart = create_cart(owner, discount)

    n = int(input("Enter number of items: "))

    for j in range(n):

        print(f"\nItem {j+1}")

        name = input("Item name: ")
        price = float(input("Price: "))
        qty = int(input("Quantity: "))

        add_to_cart(cart, name, price, qty)

    all_carts.append(cart)


# ---------- Display ----------

for cart in all_carts:

    print("\n----------------------")
    print("Customer:", cart["owner"])

    print("Items:")

    for item in cart["items"]:

        print(item)

    print("Final Total:", calculate_total(cart))


# ---------- Tuple Demo ----------

print("\nTuple Immutability Demo")

product_name = input("Enter product name: ")
old_price = float(input("Enter old price: "))
new_price = float(input("Enter new price: "))

price_info = (product_name, old_price)

print("Old Tuple:", price_info)

updated_tuple = update_price(price_info, new_price)

print("Updated Tuple:", updated_tuple)


try:

    price_info[1] = 9999

except TypeError:

    print("Tuple cannot be modified because tuples are immutable.")