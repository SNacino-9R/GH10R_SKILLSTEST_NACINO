from pyscript import document, display

def make_order(event):
    name = document.getElementById("cust_name").value
    address = document.getElementById("cust_address").value
    contact = document.getElementById("cust_contact").value

    total = 0
    orders = []

    if document.getElementById("angus_steak").checked:
        orders.append("Angus Steak")
        total += 499

    if document.getElementById("crispy_chicken_wings").checked:
        orders.append("Crispy Chicken Wings")
        total += 399

    if document.getElementById("creme_brulee").checked:
        orders.append("Crème Brûlée")
        total += 199

    if document.getElementById("meat_platter").checked:
        orders.append("Meat Platter")
        total += 599

    if not orders:
        order_text = "No items selected."
    else:
        order_text = ", ".join(orders)

    result = f"""
   Order Summary
    Name: {name}
    Address: {address}
    Contact: {contact}
    Items: {order_text}
    Total: {total:.2f}
    Thank you for ordering from Aromata!
    """

    document.getElementById("output").innerHTML = ""
    display(result, target="output")
