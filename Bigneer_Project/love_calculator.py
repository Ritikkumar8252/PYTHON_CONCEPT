def Calculate_love_score(name1, name2,count1,count2):
    str1 = "true"
    str2 = "love"
    for i in str1:
        '''here we not use if else statemen becuse 
        if i present in name twice the count only once at a time after condition  is true
        '''
        count1 += name1.count(i)    
        count1 += name2.count(i)

    for i in str2:
        count2 += name1.count(i)
        count2 += name2.count(i)

    count1= str(count1)
    count2= str(count2) 

    print(f"The Love Score  is :{int(count1 + count2)}")

name1 = input("enter name1 :").lower()
name2 = input("enter name2 :").lower()
Calculate_love_score(name1 , name2,count1=0,count2=0)