#latihan konversi satuan temperatur

#program konversi celcius ke satuan lain

print ("\nPROGRAM TEMPERATUR SUHU\n")

celcius = float(input("masukkan suhu celcius ="))
print ("suhu celcius adalah =", celcius, " celcius")

#reamur
reamur = (4/5) * celcius
print ("suhu dalam reamur adalah =", celcius, "reamur")

#fahreinheit
fahreinheit = ((9/5) * celcius) + 32
print ("suhu dalam fahreinheit adalah =", celcius, "fahreinheit")

#kelvin
kelvin = celcius + 273
print ("suhu dalam kelvin adalah =", celcius, "kelvin")


#fahreinheit to celcius
suhu = float (input("masukkan suhu fahreinheit="))
celcius = (5/9) * (suhu - 32)
print ("suhu dalam celcius adalah =", suhu, "celcius")

#fahreinheit to kelvin
kelvin = (5/9) * suhu - 273
print ("suhu dalam kelvin adalah =", suhu, "kelvin")