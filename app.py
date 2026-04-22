class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def show_info(self):
        print(f"{self.name} | Бағасы: {self.price} | Саны: {self.quantity}")


class Cart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_cart(self):
        total = 0
        print("\nСебет:")
        for p in self.products:
            p.show_info()
            total += p.price
        print("Жалпы сумма:", total)


class User:
    def __init__(self, name):
        self.name = name
        self.cart = Cart()

    def add_to_cart(self, product):
        self.cart.add_product(product)

    def show_cart(self):
        self.cart.show_cart()


# ---- MAIN PROGRAM ----
def main():
    p1 = Product("Телефон", 200000, 5)
    p2 = Product("Ноутбук", 500000, 3)
    p3 = Product("Құлаққап", 30000, 10)

    user = User("Ali")

    while True:
        print("\n=== Интернет-дүкен ===")
        print("1 - Тауарларды көру")
        print("2 - Себетке қосу")
        print("3 - Себетті көру")
        print("4 - Шығу")

        choice = input("Таңдау: ")

        if choice == "1":
            print("\nТауарлар:")
            print("1 - ", end="")
            p1.show_info()
            print("2 - ", end="")
            p2.show_info()
            print("3 - ", end="")
            p3.show_info()

        elif choice == "2":
            num = input("Қай тауарды қосасыз? (1-3): ")
            if num == "1":
                user.add_to_cart(p1)
            elif num == "2":
                user.add_to_cart(p2)
            elif num == "3":
                user.add_to_cart(p3)
            else:
                print("Қате таңдау!")

        elif choice == "3":
            user.show_cart()

        elif choice == "4":
            print("Шығу...")
            break

        else:
            print("Қате енгізу!")


if __name__ == "__main__":
    main()
