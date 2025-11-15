from abc import ABC, abstractmethod

class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Montant invalide")
        self._montant = montant

    @abstractmethod
    def payer(self) -> str:
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        if not numero.isdigit() or len(numero) not in (13, 16):
            raise ValueError("Numéro invalide")
        if not cvv.isdigit() or len(cvv) != 3:
            raise ValueError("CVV invalide")
        self._numero = numero
        self._cvv = cvv

    def payer(self) -> str:
        return f"Paiement CB de {self._montant}€ avec ****{self._numero[-4:]}"


class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("Email invalide")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"Paiement PayPal de {self._montant}€ pour {self._email}"


class Crypto(Paiement):
    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        if reseau.upper() not in ("BTC", "ETH"):
            raise ValueError("Réseau invalide")
        self._wallet_id = wallet_id
        self._reseau = reseau.upper()

    def payer(self) -> str:
        return f"Paiement Crypto de {self._montant}€ via {self._reseau}, wallet {self._wallet_id[:6]}..."


def traiter_paiements(liste):
    for p in liste:
        print(p.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(120, "1234567812345678", "123"),
        CarteBancaire(50, "5555444433332222", "456"),
        PayPal(75, "ali@gmail.com", "tok123"),
        PayPal(150, "sara@example.com", "abc987"),
        Crypto(200, "WLT987654321", "BTC"),
        Crypto(99, "ETH4455667788", "ETH"),
    ]
    traiter_paiements(paiements)
