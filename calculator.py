def topla(a, b):
    return a + b

def cikar(a, b):
    return a - b

def carp(a, b):
    return a * b

def bol(a, b):
    if b == 0:
        raise ValueError("Sifira bolunemez!")
    return a / b

if __name__ == "__main__":
    print("Toplama:", topla(10, 5))
    print("Cikarma:", cikar(10, 5))
    print("Carpma:", carp(10, 5))
    print("Bolme:", bol(10, 5))
