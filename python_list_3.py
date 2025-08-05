#1
list_1 = str(input("vvedit chisla: "))
chisla_1 = list_1.split()
poyasnennya_1 =[]
count_1 = 0
for i in range (1,len(chisla_1)):
    if chisla_1[i] > chisla_1[i-1]:
        count_1 += 1
        poyasnennya_1.append(f"{chisla_1[i]}>{chisla_1[i-1]}")
print(f"kilkist chisel bilshih za poperedni = {count_1}")
print(f"poyasnennya: {poyasnennya_1}")
#2
list_2 = str(input("vvedit elementy: "))
chisla_2 = list_2.split()
if_true_2 = 0 
new_list = []
for i in range (0, len(chisla_2)):
    for j in range (0, len(chisla_2)):
        if chisla_2[i] == chisla_2[j]:
            if_true_2 += 1
    if if_true_2 == 1:
        new_list.append(chisla_2[i])
    if_true_2 = 0
print(f"new list: {new_list}")
#3
list_3 = str(input("vvedit elementy: "))
chisla_3 = list_3.split()
max_count_3 = []
current_count_3 = [chisla_3[0]]
for i in range(1, len(chisla_3)):
    if int(chisla_3[i]) > int(chisla_3[i - 1]):
        current_count_3.append(chisla_3[i])
    else:
        if len(current_count_3) > len(max_count_3):
            max_count_3 = current_count_3
        current_count_3 = [chisla_3[i]] 
if len(current_count_3) > len(max_count_3):
    max_count_3 = current_count_3
couunt_3 = len(max_count_3)
print(f"kilkist maximalnoyi dovjiny: {couunt_3}")
print(f"maximalna dovjina:{max_count_3}")
#4
list_4 = str(input("vvedit elementy: "))
kilkist_zsuviv_4 = int(input("vvedit kilkist zsuviv: "))
chisla_4 = list_4.split()
new_list_4 = []
number_4 = len(chisla_4)
for i in range (0,kilkist_zsuviv_4):
    new_list_4.append(chisla_4[-1])
    for j in range(0, (number_4-1)):
        new_list_4.append(chisla_4[j])
    chisla_4 = new_list_4.copy()
    new_list_4.clear()
print(f"noviy text: {chisla_4}")
#5
list_5_1 = str(input("vvedit elementy: "))
chisla_5_1 = list_5_1.split()
list_5_2 = str(input("vvedit elementy: "))
chisla_5_2 = list_5_2.split()
#5.1
new_list_5_1 = chisla_5_1 + chisla_5_2
print(f"список, що містить елементи обох списків: {new_list_5_1}")
#5.2
new_list_5_2 = []
for i in range (0, len(new_list_5_1)):
    if new_list_5_1[i] not in new_list_5_2:
        new_list_5_2.append(new_list_5_1[i])
print(f"список, що містить елементи обох списків без повторень: {new_list_5_2}")
#5.3
new_list_5_3 = []
for i in range(0,len(chisla_5_1)):
    for j in range(0,len(chisla_5_2)):
        if chisla_5_1[i] == chisla_5_2[j]:
            new_list_5_3.append(chisla_5_1[i])
print(f"список, що містить елементи спільні для двох списків: {new_list_5_3}")
#5.4
new_list_5_4 = []
is_true_5_4 = 0
for i in range(0,len(chisla_5_1)):
    for j in range(0,len(chisla_5_2)):
        if chisla_5_1[i] == chisla_5_2[j]:
            is_true_5_4 = 1
    if is_true_5_4 == 0: 
        new_list_5_4.append(chisla_5_1[i])
    is_true_5_4 = 0
for i in range(0,len(chisla_5_2)):
    for j in range(0,len(chisla_5_1)):
        if chisla_5_2[i] == chisla_5_1[j]:
            is_true_5_4 = 1
    if is_true_5_4 == 0: 
        new_list_5_4.append(chisla_5_2[i])
    is_true_5_4 = 0
print(f"список, що містить тільки унікальні елементи кожного зі списків: {new_list_5_4}")
#5.5
max_5_1 = int(chisla_5_1[0])
min_5_1 = int(chisla_5_1[0])
for i in range(1, len(chisla_5_1)):
    if int(chisla_5_1[i]) > int(max_5_1):
        max_5_1 = chisla_5_1[i]
    elif int(chisla_5_1[i]) < min_5_1:
        min_5_1 = chisla_5_1[i]
max_5_2 = int(chisla_5_2[0])
min_5_2 = int(chisla_5_2[0])
for i in range(1, len(chisla_5_2)):
    if int(chisla_5_2[i]) > int(max_5_2):
        max_5_2 = chisla_5_2[i]
    elif int(chisla_5_2[i]) < min_5_2:
        min_5_2 = chisla_5_2[i]
print(f"minimalnye chislo pershogo spisku: {min_5_1}")
print(f"maximalnye chislo pershogo spisku: {max_5_1}")
print(f"minimalnye chislo drugogo spisku: {min_5_2}")
print(f"maximalnye chislo drugogo spisku: {max_5_2}")
#6
list_6 = str(input("vvedit elementy: "))
chisla_6 = list_6.split()
chisla_6.sort()
new_chisla_6 = []
print(chisla_6)
new_chisla_6.append(chisla_6[0])
counter = len(chisla_6)
for i in range (1,counter):
    new_chisla_6.append(chisla_6[-i])
    new_chisla_6.append(chisla_6[i])
for i in range (1,counter):
    new_chisla_6.pop()
print(f"noviy spisok: {new_chisla_6}")