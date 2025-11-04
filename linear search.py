lista = [2, 34, 5, 23, 18, 13, 7, 11]

found = False

search_term = int(input('Enter search term: '))

for x in range(len(lista)):
    if(search_term == lista[x]):
       found = True

if (found == True):
       print('Found data item')

else:
    print('Data item not found')
       
