import sys
import random



sernum = []
'''


#while s<len(sernum):

setsernum = set(sernum)
if len(sernum) == len(setsernum):
    print("Все элементы уникальны")
else:
    print("Есть одинаковые")

for item in sernum:
    count = sernum.count(item)
    if count > 1:
        print(f"Элемент {item} встречается {count} раз")
'''    

def generator(numbers):
    print('Введите год и месяц для генерации серийного номера и количество необходимых.')
    year = int(input('Введите год(2023,2024):'))
    month = int(input('Введите месяц (1-12):'))
    numnum = int(input('Введите количество требуемых номеров(1-800): '))
    numbers_new = []
    year_now = {}
    year_2023 = {1:55000,
            2:56000,
            3:57000,
            4:58000,
            5:59000,
            6:60000,
            7:61000,
            8:62000,
            9:63000,
            10:64000,
            11:65000,
            12:66000
            }
    year_2024 = {1:67000,
            2:68000,
            3:69000,
            4:70000,
            5:71000,
            6:72000,
            7:73000,
            8:74000,
            9:75000,
            10:76000,
            11:77000,
            12:78000
            }

    if year==2023:
        year_now = year_2023
    else:
        year_now = year_2024

    month_code = year_now.get(month)

    while numnum>0:
        code  = random.randint(month_code, (month_code+999))
        #print(code)

        if code in numbers:
            print (code, ' exist!')            
        else:
            #numbers.append(code)
            numbers_new.append(code)
            numnum = numnum -1

    print('Сгенерировано ', len(numbers_new), ' номеров.')
    numbers.extend(numbers_new)
    print(numbers_new)
    numbers_new.sort()
    
    for item in numbers_new:
            print('J0'+str(item))
    return numbers

def exit_prg():
    print("Exiting the program...")
    sys.exit(0)
    
def fileopen(numbers):
    with open(r"num.txt", "r") as file:
        nums = file.read().splitlines()
    print(nums)
    numbers.extend(nums)
    print('Номера считаны!')
    return numbers

def filesave(numbers):
    with open(r"num.txt", "w+") as file:
        for item in numbers:
            file.write("%s\n" % item)
    print('Номера записаны!')
    return

def menu(numbers):
    a = int(input('1-печать, 2-читать, 3-писать, 4-генератор, 5-очистить , 0-выход: '))
    if a == 1:
        for item in numbers:
            print('J0'+str(item))
        return numbers
    elif a == 2:
        fileopen(numbers)
        return numbers
    elif a == 3:
        filesave(numbers)
        return numbers
    elif a == 4:
        generator(numbers)
        return numbers    
    elif a == 5:
        numbers = []
        return numbers
    elif a == 0:
        exit_prg() 
    else:
        return

while True:
    sernum = menu(sernum)
