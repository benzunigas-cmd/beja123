import random
lista1 = list( range( 0, random.randint( 10,100 ),random.randint(1,5)))
lista2= list(range(0,random.randint(10,100),random.randint(1,5)))
print("lista1:",lista1)
print("lista2:",lista2)

lista3=lista1+lista2
repetidos=[]

for i in lista1:
    for j in lista2:
        if i == j:
            repetidos.append(i)
            
for a in repetidos:
    lista3.remove(a)
lista3.sort(reverse=True)
print("lista3:", lista3)
    


    