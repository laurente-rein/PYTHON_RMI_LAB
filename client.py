# client.py
# Equivalent to Client.java
import Pyro5.api

def main():
    try:
        # Same as registry.lookup("laptop") on 127.0.0.1:9000
        laptop = Pyro5.api.Proxy("PYRO:laptop@127.0.0.1:9000")

        laptop_name = laptop.getName()
        laptop_description = laptop.getDescription()
        price = laptop.getPrice()

        print("Name:" + laptop_name)
        print("Description: " + laptop_description)
        print("Price: " + str(price))
    except Exception as e:
        print("Exception in client side", e)


if __name__ == "__main__":
    main()
