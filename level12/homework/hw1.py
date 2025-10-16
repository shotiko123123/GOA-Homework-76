#პირობითი ოპერატორები გამოიყენება პროგრამაში იმ კოდის შესასრულებლად,
# რომელიც უნდა შესრულდეს მხოლოდ გარკვეული პირობ(ებ)ის დაკმაყოფილების შემთხვევაში

for i in range (51):
    print('Hello World')

#4) while ციკლის მეშვეობით გამოიტანეთ რიცხვები 3-დან 17-ის ჩათვლით.
i = 3
while i <= 18:
    print(i)
    i += 1

#5) მომხმარებელს შემოატანინეთ პაროლი, შემდეგ კი შედეგი შეინახეთ ცვლადში. შექმენით პირობა თუ
# ის უდრის "1234"-ს დაბეჭდეთ "Password is correct", სხვა შემთხვევაში დაბეჭდეთ "Password is incorrect".

user = int(input('Enter Password: '))
if user == '1234':
    print('password is correct')
else:
    print('password is incorrect')

#6) შექმენით ცვლადი სადაც შეინახავთ მომხმარებლის მიერ შემოყვანილი ცხოველის სახეობას.
# თუ სახეობა უდრის "ძაღლი" დაბეჭდეთ "woaf! woaf!", სხვა შემთხვევაში "შენ არ გყავს ძაღლი"

user1 = input('Enter Animal: ')
if user1 == 'dog':
    print('woaf woaf')
else:
    print('you dont have dog')

