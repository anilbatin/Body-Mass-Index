while True:

  #Boy bilgisini al
  print("Boyunuzu Metre cinsinden giriniz:")
  a = float(input())
  
  #Kilo bilgisini al
  print("Kilonuzu Kilogram cinsinden giriniz:")
  b = float(input())
  
  #Hesaplamaya geç
  c = b / (a**2)
  
  #Sonucu ekrana ver
  print(f"Vücut kitle endeksiniz: {c:.2f}")
  if c < 18.5:
      print("Zayıf")
  elif c >= 18.5 and c <= 24.9:
   print("Normal")
  elif c >= 25 and c <= 29.9:
     print("Kilolu")
  elif c >= 30 and c <= 34.9:
     print("1. Derece Obez")
  elif c >= 35 and c <= 39.9:
     print("2.Derece Obez")
  else:
     print("3.Derece Obez")




