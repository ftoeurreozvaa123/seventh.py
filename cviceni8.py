class invalidData(Exception):
    pass


class Osoba:
    def __init__(self, jmeno, prijmenim, vek):
        self.jmeno = jmeno
        self.prijmeni = prijmenim
        self.vek = vek


if __name__ == "__main__":
    o = Osoba("Jan Novak", "4688764322098765", "jan@novak.com")
    o.jmeno = "23456776" 
    o.telefon = "fvvikgjrgijdfv"
    o.email = "xxx1" 

    x = "aaa"
    if x.isalpha()
    if x.isnumeric()
     
