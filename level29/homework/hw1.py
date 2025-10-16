#1)მოცემულია სტრინგი "PythonProgramming".
#ამოიღე პირველი 6 სიმბოლო და დაბეჭდე გამოიყენეთ slicing
sti = 'PythonProgramming'
print(sti[0:6])

#2)მოცემულია სია numbers = [10, 20, 30, 40, 50, 60, 70].
#ამოიღე მხოლოდ შუა 3 ელემენტი და დაბეჭდე გამოიყენეთ slicing (მინუს ინდექსებითაც)
numbers = [10, 20, 30, 40, 50, 60, 70]
print(numbers[-5:-2])
print(numbers[2:5])

#3)მოცემულია სტრინგი "HelloWorld".
#დაბეჭდეთ Hello ტერმინალში slicing ის გამოყენებით (მინუს ინდექსებითაც)
hi = "HelloWorld"
print(hi[-10:-5])

#3)მოცემულია სია letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g'].
#დაბეჭდე ყოველ პირველი მესამე მეხუთე ელემენტები გამოიყენეთ indexing (მინუს ინდექსებითაც)
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
print("დადებითი ინდექსებით:")
print(letters[0])
print(letters[2])
print(letters[4])

print("უარყოფითი ინდექსებით:")
print(letters[-7])
print(letters[-5])
print(letters[-3])

#4)მოცემულია სტრინგი "Information".
#ამოიღე "forma" ნაწყვეტი slicing-ით (მინუს ინდექსებითაც)
inf = "Information"
print(inf[-9:-5])
print(inf[2:6])

#5)მოცემულია სტრინგი "abcdefghijklmno".
#შექმენი სამი სხვადასხვა სლაისი:
#პირველი შეიცავდეს მხოლოდ a დან d მდე ასოებს
#მეორე – შეიცავდეს j დან o მდე ასოებს
#მესამე – შეიცავდეს f დან j მდე ასოებს

ragac = "abcdefghijklmno"
print(ragac[0:4])
print(ragac[-6:-1])
print(ragac[6:10])