d={10:100,20:200,30:300}
print(d[10])

# for i in dict: 
for i in d.keys():    
    print(i)# to print keys only

d[20]=20000
print(d)#updating

del d[20]
print(d)#deleting the key,value pair 

d[60]=67
print(d)

help(dict)