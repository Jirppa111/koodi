class Maksukortti:
    def __init__(self, alkusaldo: float):
        self.saldo = alkusaldo

    def syo_edullisesti(self):
        if self.saldo >= 2.60:
            self.saldo -= 2.60

    def syo_maukkaasti(self):
        if self.saldo >= 4.60:
            self.saldo -= 4.60

    def lataa_rahaa(self, lisays: float):
        if lisays < 0:
            raise ValueError("Kortille ei voi ladata negatiivista summaa")
        self.saldo += lisays

    def __str__(self):
        return f"Kortilla on rahaa {self.saldo:.1f} euroa"
