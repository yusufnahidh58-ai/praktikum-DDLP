def main() :
    celcius = float(input("masukkan suhu dalam celcius:"))
    
    fahrenheit = celcius * 9/5 + 32
    kelvin = celcius + 273
    reamur = celcius * 4/5

    print(f"suhu dalam fahrenheit adalah: {fahrenheit}")
    print(f"suhu dalam kelvin adalah: {kelvin}")
    print(f"suhu dalam reamur adalah: {reamur}")
if __name__=="__main__":
    main()
    
def Fahrenheit() :
    Fahrenheit = float(input("masukkan suhu dalam Fahrenheit:"))

    celcius = Fahrenheit (9/5 * celcius) +32
    Reamur = Fahrenheit (9/4 * Reamur) +32
    Kelvin = Fahrenheit 