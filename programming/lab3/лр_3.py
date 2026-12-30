# Лабораторная работа №3
#вариант 14

p=int(input())#кол-во месяцев
mounth=['','январь','февраль', 'март', 'апрель', 'май', 'июнь', 'июль', 'август',
        'сентябрь', 'октябрь', 'ноябрь', 'декабрь']
name=p%12
print(mounth[name])


def slon(x,y):
    xod=[]
    for i in range(1,9):
        if i==y:
            continue
        else:
            xod.append([x,i])
    for j in range(1,9):
        if j==x:
            continue
        else:
            xod.append([j,y])
    return xod

def phers(x,y):
    rx,ry = x,y
    xod=[]
    while x>1 and y>1:
        xod.append([x-1,y-1])
        x=x-1
        y=y-1
    x,y=rx,ry
    while x>1 and y<8:
        xod.append([x-1,y+1])
        x=x-1
        y=y+1
    x,y=rx,ry
    while x<8 and y<8:
        xod.append([x+1,y+1])
        x=x+1
        y=y+1
    x,y=rx,ry
    while x<8 and y>1:
        xod.append([x+1,y-1])
        x=x+1
        y=y-1
    return xod

a_b=[int(input()), int(input())]#белая
c_d=[int(input()), int(input())]#черная
e_f=[int(input()), int(input())]

#1v a_b=phers c_d=slon
if e_f not in phers(a_b[0],a_b[1]):
    print('NO')
elif e_f in slon(c_d[0],c_d[1]):
    print('NO')
else:
    print('YES')

#2v a_b=slon c_d=phers
if e_f not in slon(a_b[0],a_b[1]):
    print('NO')
elif e_f in phers(c_d[0],c_d[1]):
    print('NO')
else:
    print('YES')

print('hello!')
