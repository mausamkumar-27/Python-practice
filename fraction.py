class Fraction:
    def __init__(self,n,d):
        self.num=n
        self.den=d
    def __str__(self):
        return f"{self.num}/{self.den}"
    def __add__(self, other):
        temp_num=self.num*other.den+other.num*self.den
        temp_den=self.den*other.den
        return Fraction(temp_num,temp_den)
    def __mul__(self,other):
        temp_n1=self.num*other.num
        temp_n2=self.den*other.den
        return Fraction(temp_n1,temp_n2)
    def __truediv__(self, other):
        temp_n3=self.num*other.den
        temp_n4=self.den*other.num
        return Fraction(temp_n3,temp_n4)
        
a=Fraction(5,6)
b=Fraction(1,3)
c=a+b
d=a*b
e=a/b
print(c)
print(a)
print(d)
print(e)
