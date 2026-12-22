class Fraction:
    def __init__(self,n,d):
        self.num=n
        self.den=d
    def __str__(self):
        return f"{self.num}/{self.den}"
    def __add__(self, other):
        return 
a=Fraction(5,6)
print(a)
