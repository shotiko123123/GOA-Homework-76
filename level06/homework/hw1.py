#1)მომხმარებელს შემოატანინეთ ორი რიცხვი,შეადარეთ ეს ორი რიცხვი ერთმანეთს(გამოიყენეთ შედარების ოპერატორები(>, <, ==)

user1 = int(input('Enter Number: '))
user2 = int(input('Enter Second Number: '))

if user1 > user2:
    print('პირველი რიცხვი მეტია მეორეზე')
elif user1 < user2:
    print('პირველი რიცხვი ნაკლებია მეორეზე')
else:
    print('ორივე რიცხვი ტოლია')

##2)შექმენით 5 ცვლადი,3 ცვლადში შეინახეთ რიცხვები რომლებიც იქნებაინ სტრინგის ტიპის,დანარჩენ 2 ცვლადში შეინახეთ
#  ჩვეულებრიბი ინტეჯერები,შენი დავალებაა იპოვო ამ ხუთი რიცხვის ნამრავლი,შემდეგ ეს ნამრავლი გაყავი რიცხვების
#  რაოდენობაზე და დაპრინტე საბოლოო შედეგი,გამოიყენე შეაბამისი ფუნქცია რომ გადააქციო სტრინგი რიცხვები ინტეჯერად

pirveli = '1'
meore = '2'
mesame = '3'
meotxe = 4
mexute = 5

num1 = int(pirveli)
num2 = int(meore)
num3 = int(mesame)

gamravleba = num1 * num2 * num3 * meotxe * mexute

sashualo = gamravleba / 5
print("ხუთი რიცხვის ნამრავლი არის:", gamravleba)
print("ნამრავლის საშუალო მნიშვნელობა (ნამრავლი / 5) არის:", sashualo)

##3)მომხმარებელს შემოატანინეთ სამი სტრინგ ტიპის მნიშვნელობა ასევე შემოატანინეთ ერთი ინტეჯერი,თქენი დავალებაა
#  მომხმარებლის მიერ შემოყვანილ სამ სტრინგზე მოახდინოთ კონკატინაცია და შეინახოთ ცალკე ცვლადში ეს სამი
# გადაბმული სტრინგი,კონკატინაციის შემდეგ კი გაამრავლეთეს ეს მთლიანი სტრინგი მომხმარებლის მიერ შემოყვანილ რიცხვზე

pir = input("Enter Your Name: ")
meo_sport = input("Enter Your Favorite Sport: ")
mes_game = input("Enter Your Favorite Game: ")
age = int(input("Enter Your Age: "))

all_text = pir + " " + meo_sport + " " + mes_game

result = all_text * age

print("შედეგი:", result)

#4)კომენტარის სახით ახსენით თუ რომელი ლოგიკური ოპერატორები ვისწავლეთ და რომელი ოპერატორის
#  დროს რას უფრო ენიჭება უპირატესობა(True , False) და რატომ

#True and false 
#True or false 
#თუ წერია True and false არის True
#თუ წერია Ture and Truse არის True
#თუ წერია True or false არის false
#თუ წერია false or flase არის false

#5)გვერდით მიუწერეთ რას გამოიტანს შემეგი ოპერაციები

#     (and)                             (or)
#True and True -- True      |   True or True -- True           
#True and False -- True     |   True or False -- False
#False and True -- True     |   False or True -- False
#False and False -- False   |   False or False -- False

#6)მოიყვანე მაგალითები and და or ოპერატორებზე,დაპრინტე და გაუშვით ტერმინალში და ნახეთ შედეგი
print(True and False) #false
print(False and True) #false

print(True or False) #true
print(False or True) #true

#7)შექმენი 4 ცვლადი სადაც შეინახავთ სხვადასხვა მონაცემთა ტიპებს და შენი დავალებაა რომ
#  გაიგო ამ ცვლადებში შენახული მონაცემების ტიპები(გამოიყენეთ შესაბამისი ფუნქცია)

saxeli = 'shotiko'
saxelii = 15
gvari = 10.5
gvarii = True

print('პირველი ცვლადის ტიპია', type(saxeli))
print('მეორე ცვლადის ტიპია', type(saxelii))
print('მესამე ცვლადის ტიპია', type(gvari))
print('მეოთხე ცვლადის ტიპია', type(gvarii))

#8)მომხმარებელს შემოატანინე 3 მნიშნველობა,ერთის ტიპი იყოს float ერთის integer ერთის string და დაპრინტეთ 
# ისინი(გამოიყენეთ შესაბამისი ფუნქციები რომ შემოყვანილ მნიშვნელობებს ქონდეთ შესაბამისი ტიპი
#(note:მომხმარებელს რომ შემოყავს მნიშვნელობა თავიდან ყოველთვის არის სტრინგი),თუ ფლოათს
#შემოიყვანს მომხმარებელი გახადეთ ინფუთი floaT ტიპის თუ ინტეჯერს შემოიყვანს გახადეთ ინფუთი ინტეჯერ ტიპის

fir = float(input('Enter Number float: '))
firr = int(input('Enter Number integer: '))
firrr = input('Enter Name string: ')

print("შეყვანილი float არის:", fir, "ტიპი: ", type(fir))
print("შეყვანილი integer არის:", firr, "ტიპი:", type(firr))
print("შეყვანილი string არის:", firrr, "ტიპი:", type(firrr))

