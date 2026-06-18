#In this file, I have included my exercises about lists, sets, and dictionaries for us in Arak.
#In Python, we delimit lists with [] and we can have duplicate data. Also, order is important in this data type.
sport = ['football','mma','car_match']
time_pakhsh = [2,3.3,8]
#print(time_pakhsh[1])
#print(sport.index('mma'))
#print(time_pakhsh[1])
#___________________________
#print(type(sport))
#____________________________
keshavarzi = {1:'kasht',2:'dasht',3:'bardasht'}
#print(keshavarzi[2])
#_______________________________
bank ={
    'user1':{'name':'ali','prop':20}
    ,'user2':{'name':'sara','prop':58 }
}
#print(bank['user2']['name'])
#____________________________________
li_st =[23, 'amir', 'man']
tup_el=(18 , 'sara', 'women')
#li_st[1]='koorosh'
#print(li_st[1])
#As an example, in a tuple, new data cannot be replaced, unlike a list where this is possible.
#tup_el[1]='hana'
#print(tup_el[1])
#____________________
s_et =set()
s_et.add(4)
s_et.add("mmd")
print(s_et)