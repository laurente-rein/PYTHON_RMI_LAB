# server.py
# Equivalent to Server.java + ProductImpl.java + ServerImpl.java
# (ServerImpl.java is empty in the Java project, so nothing extra is needed for it.)
import Pyro5.api
from product import Product

# ---------- ProductImpl.java ----------
@Pyro5.api.expose  # makes the methods callable remotely (like "implements Remote")
class ProductImpl(Product):
    def __init__(self, new_name, new_description, new_price):
        self.name = new_name
        self.description = new_description
        self.price = new_price

    def getName(self):
        return self.name

    def getDescription(self):
        return self.description

    def getPrice(self):
        return self.price

# ---------- Server.java ----------
def main():
    try:
        print("Server is booting....")

        # Create the product objects (same data as Server.java)
        p1 = ProductImpl("Laptop", "Lenovo laptop", 800000.0)
        p2 = ProductImpl("Mobile", "MI 9 mobile", 24000.0)
        p3 = ProductImpl("Bag", "Branded bag", 800.0)
        p4 = ProductImpl("Charger", "MI Charger", 230.0)

        # Same host/port as LocateRegistry.getRegistry("127.0.0.1", 9000)
        daemon = Pyro5.api.Daemon(host="127.0.0.1", port=9000)

        # Same as registry.bind("laptop", stub1) ... : register each object under a name
        daemon.register(p1, objectId="laptop")
        daemon.register(p2, objectId="ram")
        daemon.register(p3, objectId="bag")
        daemon.register(p4, objectId="charger")

        print("Registered objects: laptop, ram, bag, charger")
        print("Server is ready and waiting for clients on 127.0.0.1:9000")
        daemon.requestLoop()  # keep the server running
    except Exception as e:
        print("Server error", e)


if __name__ == "__main__":
    main()
