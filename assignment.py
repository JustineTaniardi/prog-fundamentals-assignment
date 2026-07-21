# print("My name is Justine") 
# print("I like Python") 

name = input('Masukkan Namamu : ')
print('Halo ' + name + ', Selamat Siang!')



num = int(input('Masukkan Angka : '))

if num % 2 == 0 :
	print('angka ' + str(num) + ' adalah angka genap') 
else :
	print('angka ' + str(num) + ' adalah angka ganjil')

score = int(input('Masukkan Nilai :'))

if score > 90 and score <= 100 :
	print('Grade A')
elif score > 80 :
	print('Grade B')
elif score > 70 :
	print('Grade C')
else :
	print('Grade D')
