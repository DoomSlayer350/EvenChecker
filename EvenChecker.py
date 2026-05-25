user_input = input("Type some numbers - \n\n")

list_of_str = user_input.split()

list_of_num = []

for string in list_of_str:
    number = int(string)
    list_of_num.append(number)
    
check_even = [n%2 == 0 for n in list_of_num]

even = []
#print(list_of_num)
for index, boolean in enumerate(check_even):
    if boolean == True:
        num = list_of_num[index]
        even.append(num)
print()
print(even)
