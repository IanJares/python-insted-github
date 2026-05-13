def gasto(a,b):
   kml = a/b
   if kml < 8: print('Carro bêbado.')
   elif kml >= 8 < 15: print("Econômico bixão.")
   else: print("Troco por nada, carro comportado, não bebe e não fuma.")

km = int(input('Quantos km rodados patrão: '))
l = int(input('Quantos litros na brincadeira: '))
gasto(km,l)