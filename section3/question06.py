list1=['bhopal','indore','betul','lucknow','gorakhpur','basti','sant kabir','patna']
print(list1[:4])
print(list1[4:])
list1.append('pratapgarh')
city=list1[0]
list1.remove(city)
print(list1)

tup1=tuple(list1)
print(tup1)
