import sys

article = input("Enter your item !: ")

if (article == "stylo" or article.lower() == "stylo"):
    quantity = int(input("Quantity: "))
    price = 4
    if quantity == 1:
        print(f'To pay : 4.00 DH')
        sys.exit(0)
    elif quantity > 1:
        discount = float(input("discount (in %): "))
        total = price * quantity
        displayd = (total * discount) / 100
        amount = total - displayd
        print(f'\nTotal : {total:.2f} DH\nDiscount : {displayd:.2f} DH\nTo pay : {amount:.2f} DH')
        sys.exit(0)


price = float(input("What is the price of the item !: "))
quantity = int(input("Quantity: "))
discount = float(input("discount (in %): "))

total = price * quantity
displayd = (total * discount) / 100
amount = total - displayd

print(f'\nTotal : {total:.2f} DH\nDiscount : {displayd:.2f} DH\nTo pay : {amount:.2f} DH')
