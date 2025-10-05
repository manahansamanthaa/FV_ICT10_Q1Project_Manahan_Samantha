from pyscript import display


title= "Order your Food!"
description= "Input order, name, address, and mobile number! :))"

display(title, target="webtitle")
display(description, target="desc1")


from pyscript import document, display


def generate(e): #we put e for event handling
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    mobile_number = document.getElementById("mobile_number").value

 #multiline
    profile = f"""
Profile: 
    Name    : {name}
    Address : {address}
    Mobile number  : {mobile_number}
    """

document.getElementById("message").innerText = profile


food_menu = {
    "Corndogs": 99,
    "Ttteokbokki": 99,
    "Odeng": 50,
    "SpicyNoodles" : 100,
    "Bingsu": 99,
    "BananaMilk": 30,
 }

num_items = random.randint(1, len(food_menu))

# Randomly pick items
selected_items = random.sample(list(food_menu.items()), num_items)

# Calculate the total cost
total = sum(price for item, price in selected_items)

display("Selected items:")
for item, price in selected_items:
    display(f"- {item}: ${price:.2f}")

display(f"\nTotal: ${total:.2f}")



