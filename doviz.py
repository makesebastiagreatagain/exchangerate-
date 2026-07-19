dolar = 47.14
euro = 50.23

currency = input("Döviz türünü giriniz (dolar/euro): ").lower()
amount = float(input("Miktarı giriniz: ").replace(",", "."))

if currency == "dolar":
    result = amount * dolar
    print(f"{amount} dolar = {result} TL")
elif currency == "euro":
    result = amount * euro
    print(f"{amount} euro = {result} TL")
else:
    print("Geçersiz döviz türü girdiniz.")