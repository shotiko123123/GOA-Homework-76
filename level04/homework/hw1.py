#2) კომენტარების სახით ახსენით რა არის input-ი და output-ი, მოიყავნეთ შესაბამისი მაგალითები.
#input-თით შემოყავს მომხმარებელს ნებისმიერი რამე
#output-კი გვიჩვემენს ჩვენ ტერმინალში

#3)შექმენით ცვლადი, რომელშიც შეინხავთ input ინსტრუქციით შემოტანილ მნიშვნელობას,
#შემდეგ შეამოწმებთ თუ რა ტიპის მონაცემი ინახება ამ ცვლადში და დაპრინტავთ.
cvladi = input('Enter something: ')
print("შენ მიერ შეყვანილი მონაცემის ტიპია:",type(cvladi))

#4) თიოთეული მონაცემთა ტიპისთვის (str,int,float), შექმენით 5 ცვლადი და დაუწერეთ კომენტარი
# თუ რომელ მონაცემთა ტიპს ინახავს ცვლადი.
first = 'shotiko' #str-string
firs = 'andria'   #str-string
fir = 'giorgi'    #str-string
fi = 'akuna'      #str-string
f = 'vigaca'      #str-string

second = 1 #int-integer
secon = 2  #int-integer
seco = 3   #int-integer
sec = 4    #int-integer
se = 5     #int-integer

lastt = 1.0
last = 1.1
las = 1.2
la = 1.3
a = 1.4

#5) აიღეთ 3 ცვლადი, შეინახეთ განსხავებული მონაცემთა ტიპები (str,int,float), შემდეგ type ინსტრუქციის
#  გამოყენებით შეამოწმეთ, თუ რომელ მონაცემთა ტიპს ინახავს ცვლადი.
pirveli = 'shotiko'  #str - ტიპი
meore = 16           #int - რიცხვი
mesame = 1.85        #float - ათწილადი
print('სახელის ცვლადის ტიპი არის: ', type(pirveli))
print('ასაკის ცვლადის ტიპია: ',type(meore))
print('სიმაღლის ცვვლადის ტიპია: ', type(mesame))

#6) მომხმარებელს შემოატანინეთ ორი სიტყვა, შეინახეთ ისინი ცვლადებში, მოახდინეთ მათი კონკატინაცია და დაბეჭდეთ.
erti = input('Enter name : ')
meore = input('Enter lastname : ')
print(erti  + meore)

#7) მომხმარებელს შემოატანინეთ 5 რიცხვი სხვადასხვა დამოუკიდებელი input-ების სახით,
#  თქვენი დავალებაა დაბეჭდოთ მათი საშუალო არითმეტიკული.
user1 = int(input('Enter Number: '))
user2 = int(input('Enter Number: '))
user3 = int(input('Enter Number: '))
user4 = int(input('Enter Number: '))
user5 = int(input('Enter Number: '))

საშუალო = (user1 + user2 + user3 + user4 + user5) / 5
print('შეყვანილი რიცხვების საშუალო არითმეტიკულია', საშუალო)

#8)მომხმარებელს შემოატანინეთ სახელი, გვარი, ასაკი, სიმაღლე, წონა და ამ მონაცემების
#  გამოყენებით დაბეჭდეთ ერთი დიდი წინადადება.
saxeli = input('Enter Name: ')
lastname = input('Enter Lastname: ')
age = int(input('Enter Your Age: '))
print(saxeli + lastname + age)