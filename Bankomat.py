print("Welcome to ATM !!!")


class Card:
    def __init__(self, seria, password, owner, balance):
        self.seria = seria
        self.password = password
        self.owner = owner
        self.balance = balance
        self.phone = None


card1 = Card("1234", 1234, "ali", 100_000_000)
card2 = Card("2345", 2345, "vali", 100_000_000)
cards = [card1, card2]


def is_card(cards: list):
    seria1 = input("Please enter the card`s seria >>> ")
    for item in cards:
        if item.seria == seria1:
            return item
    return None


def is_password(card: Card):
    password1 = int(input("Please enter the card`s password >>> "))
    return password1 == card.password


def view_balance(card: Card):
    print(f"Balance: {card.balance}")


def view_owner(card: Card):
    print(f"Owner: {card.owner}")


def sms_on(card: Card):
    phone = input("Enter phone to SMS on ---> ")
    card.phone = phone
    print("SMS service activated.")


def sms_off(card: Card):
    card.phone = None
    print("SMS service deactivated.")


def take_money(card: Card):
    amount = int(input("Please enter how much you want to take ---> "))
    if amount <= card.balance:
        card.balance -= amount
        print(f"You took {amount}. New balance: {card.balance}")
    else:
        print("Not enough balance!")


def add_money(card: Card):
    amount = int(input("Please enter how much you want to add ---> "))
    card.balance += amount
    print(f"You added {amount}. New balance: {card.balance}")


def change_data(card: Card):
    choice = int(input(
        "[1] ---> Change seria \n[2] ---> Change password \n[3] ---> Change owner \n[4] ---> Change balance \n[5] ---> Exit \n>>> "))
    if choice == 1:
        card.seria = input("New seria: ")
    elif choice == 2:
        card.password = int(input("New password: "))
    elif choice == 3:
        card.owner = input("New owner: ")
    elif choice == 4:
        card.balance = int(input("New balance: "))
    elif choice == 5:
        print("Exiting change menu.")
    else:
        print("Incorrect code!!!")


def main():
    card = is_card(cards)
    if not card:
        print("Card not found!")
        return

    if not is_password(card):
        print("Wrong password!")
        return

    while True:
        code = int(input(
            "\n[1] ---> View \n[2] ---> Change \n[3] ---> SMS On \n[4] ---> SMS Off \n[5] ---> Take Money \n[6] ---> Add Money \n[7] ---> Exit \n>>> "
        ))

        if code == 1:
            view_choice = int(input("[1] ---> View Balance \n[2] ---> View Owner \n[3] ---> Exit \n>>> "))
            if view_choice == 1:
                view_balance(card)
            elif view_choice == 2:
                view_owner(card)
            elif view_choice == 3:
                print("Back to main menu.")
            else:
                print("Incorrect code!!!")
        elif code == 2:
            change_data(card)
        elif code == 3:
            sms_on(card)
        elif code == 4:
            sms_off(card)
        elif code == 5:
            take_money(card)
        elif code == 6:
            add_money(card)
        elif code == 7:
            print("Exiting ATM!!!")
            break
        else:
            print("Incorrect code!!!")


main()