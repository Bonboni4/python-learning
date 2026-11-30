print("Здравствуй, мир!") #Вывод текста на экран
print("4", "8", "15", "16", "23", "42") #Вывод последовательности чисел
print("4", "8", "15", "16", "23", "42", sep="\n") #Вывод последовательности чисел в отдельные строки
print("*", "**", "***", "****", "*****", "******", "*******", sep="\n") #Вывод елки из звездочек

print("Привет,", input()) #Вывод приветствия с именем пользователя
print(input(), "- чемпион!") #Вывод текста с названием команды
print(input(), input(), input(), sep="\n") #Вывод трех введенных пользователем слов в отдельные строки
First = input() #Ввод первого слова
Second = input() #Ввод второго слова 
third = input() #Ввод третьего слова
print(third, Second, First, sep="\n")

print("I", "like", "Python", sep="***") #Вывод текста с разделителем ***
print("Привет,", input(), end="!") #Вывод приветствия с именем пользователя и восклицательным знаком в конце
Sep = input() #Ввод разделителя
First = input() #Ввод первого слова
Second = input() #Ввод второго слова 
third = input() #Ввод третьего слова
print(First, Second, third, sep=Sep) #Вывод трех введенных пользователем слов с разделителем

number = int(input());
print(number, number + 1, number + 2, sep="\n") #Вывод введенного числа и двух последующих чисел в отдельных строках

print(int(input()) + int(input()) + int(input()), sep="\n") #Вывод суммы трех введенных пользователем чисел

print((int(input()) + int(input()) + int(input()) + int(input())) * 3) #Вывод суммы четырех введенных пользователем чисел, умноженной на 3

a = int(input()) #Ввод первого числа
b = int(input()) #Ввод второго числа
print(3 * (a + b)**3 + 275 * b**2 - 127 * a - 41) #Вывод суммы двух введенных пользователем чисел

number = int(input()) #Ввод числа
print("Следующее за числом", number, "число:", number + 1)
print("Для числа", number, "предыдущее число:", number - 1) #Вывод следующего и предыдущего чисел

number = int(input()) #Ввод числа
print("Объем =", number**3)
print("Площадь полной поверхности =", 6 * number**2) #Вывод объема и площади полной поверхности куба

number1 = int(input()) #Ввод первого числа
number2 = int(input()) #Ввод второго числа
print(number1, '+', number2, '=', number1 + number2) #Вывод суммы двух введенных пользователем чисел
print(number1, '-', number2, '=', number1 - number2) #Вывод разности двух введенных пользователем чисел
print(number1, '*', number2, '=', number1 * number2) #Вывод произведения двух введенных пользователем чисел


print(int(input()) + int(input()) * (int(input()) - 1)) #Арифметическая прогрессия

number = int(input()) #Ввод числа
print(number, number*2, number*3, number*4, number*5, sep="---") #Вывод таблицы умножения на введенное число

print(int(input()) * int(input())**(int(input())-1)) #Геометрическая прогрессия

print(int(input()) // 100) #Вывод количества полных сотен в введенном числе

schollboy = int(input())
mandarini = int(input())
print(mandarini // schollboy, mandarini % schollboy, sep="\n") #Вывод количества мандаринов на каждого школьника и остатка мандаринов

print((int(input()) + 1)  // 2) #Выводит количествор выживших в войне бесконечности

mineti = int(input())
print(mineti, 'мин - это', mineti // 60, 'час', mineti % 60, 'минут.') #Вывод количества часов и минут в введенном количестве минут

n = int(input())
print((n - 1) // 4 + 1)

number = int(input())
print("Сумма цифр =", number // 100 + number // 10 % 10 + number % 10) #Вывод суммы цифр введенного числа
print("Произведение цифр =", (number // 100) * (number // 10 % 10) * (number % 10))

number = int(input())
f1 = number // 100
f2 = number // 10 % 10
f3 = number % 10
print(number)
print(f1, f3, f2, sep="")
print(f2, f1, f3, sep="")
print(f2, f3, f1, sep="")
print(f3, f1, f2, sep="")
print(f3, f2, f1, sep="") #Вывод всех перестановок цифр введенного числа

number = int(input())
print("Цифра в позиции тысяч равна", number // 1000)
print("Цифра в позиции сотен равна", number // 100 % 10)
print("Цифра в позиции десятков равна", number // 10 % 10)
print("Цифра в позиции единиц равна", number % 10) #Вывод цифр введенного числа по позициям