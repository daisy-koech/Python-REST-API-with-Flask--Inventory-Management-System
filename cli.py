import requests

server = "http://127.0.0.1:5000"
while True:
    print("1. View Inventory")
    print("2. View Product")
    print("3. Add Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Exit")

    option = input("Choose an option: ")

    # View all products
    if option == "1":
        response = requests.get(f"{server}/inventory", timeout=5)
        print(response.json())

    # View 1 product
    elif option == "2":
        product_id = input("Enter Product ID: ")
        response = requests.get(f"{server}/inventory/{product_id}", timeout=5)
        print(response.json())

    # Add a product
    elif option == "3":
        barcode = input("Enter Barcode: ")
        price = float(input("Enter Price: "))
        stock = int(input("Enter Stock: "))

        product = {
            "barcode": barcode,
            "price": price,
            "stock": stock
        }

        response = requests.post(f"{server}/inventory", json=product, timeout=10)
        print(response.json())

    # Update a product
    elif option == "4":
        product_id = input("Enter Product ID: ")
        update = {}

        price = input("New Price: ")
        if price:
            update["price"] = float(price)

        stock = input("New Stock: ")
        if stock:
            update["stock"] = int(stock)

        response = requests.patch(
            f"{server}/inventory/{product_id}",
            json=update, timeout=10
        )
        print(response.json())

    # Delete a product
    elif option == "5":
        product_id = input("Enter Product ID: ")
        response = requests.delete(f"{server}/inventory/{product_id}", timeout=5)
        print(response.json())

    # Exit
    elif option == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Try again.")
