# Java RMI to Python Pyro5

Translation of the Java RMI project `JAVA_RMI_IV` (Product, ProductImpl, Server, Client)
into a Python distributed-object system using **Pyro5**.

## Project structure

| Python file | Java equivalent |
|---|---|
| `product.py` | `Product.java` (remote interface) |
| `server.py`  | `Server.java`, `ProductImpl.java`, `ServerImpl.java` |
| `client.py`  | `Client.java` |

## Requirements

- Python 3.8 or newer
- Pyro5

```bash
pip install Pyro5
```

## How to run

Open **two terminals** in the project folder.

**Terminal 1 - start the server (run this first):**

```bash
python server.py
```

**Terminal 2 - run the client:**

```bash
python client.py
```

## Expected output

Server terminal:

```
Server is booting....
Registered objects: laptop, ram, bag, charger
Server is ready and waiting for clients on 127.0.0.1:9000
```

Client terminal:

```
Name:Laptop
Description: Lenovo laptop
Price: 800000.0
```

## Java RMI vs Pyro5 mapping

| Java RMI | Pyro5 |
|---|---|
| `interface Product extends Remote` | `class Product(ABC)` in `product.py` |
| `UnicastRemoteObject.exportObject` | `@Pyro5.api.expose` on the class |
| `LocateRegistry.getRegistry("127.0.0.1", 9000)` | `Pyro5.api.Daemon(host="127.0.0.1", port=9000)` |
| `registry.bind("laptop", stub)` | `daemon.register(obj, objectId="laptop")` |
| `registry.lookup("laptop")` | `Pyro5.api.Proxy("PYRO:laptop@127.0.0.1:9000")` |


