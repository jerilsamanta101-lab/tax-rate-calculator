#tax rate calculator
price =  float(input ('how much did u pay?'))
print (price)

if price <3000:
  tax_rate = 0.10
elif price < 10000:
  tax_rate = 0.15
else:
  tax_rate = 0.20
  

amount = price * tax_rate

print ('tax rate is:', tax_rate)
print ('tax you pay is:', amount)
