# product.py
# Equivalent to Product.java (remote interface).
# In Java: public interface Product extends Remote { getName(); getDescription(); getPrice(); }
# In Python: an abstract base class that declares the same three methods.
from abc import ABC, abstractmethod


class Product(ABC):
    """Remote interface: the methods a client may call on a Product."""

    @abstractmethod
    def getName(self) -> str:
        """Return the product name."""

    @abstractmethod
    def getDescription(self) -> str:
        """Return the product description."""

    @abstractmethod
    def getPrice(self) -> float:
        """Return the product price."""
