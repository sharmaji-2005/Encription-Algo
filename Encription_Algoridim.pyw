import random
key_file = open('Encription_key.txt',"w+")
Alphabets_Keys = list(" `1234567890-=qwertyuiop[]\\asdfghjkl;'zxcvbnm,./!@#$%^&*()_+QWERTYUIOP}{|ASDFGHJKL:\"ZCVBNM<>?")
Alphabets_Values = list(" `1234567890-=qwertyuiop[]\\asdfghjkl;'zxcvbnm,./!@#$%^&*()_+QWERTYUIOP}{|ASDFGHJKL:\"ZCVBNM<>?")
Length_of_AL = len(Alphabets_Keys)
Encription_Dict = {}
for x in range(Length_of_AL):
    Random_key=random.choice(Alphabets_Keys)
    Random_value=random.choice(Alphabets_Values)
    Encription_Dict[Random_key] = Random_value
    Alphabets_Keys.remove(Alphabets_Keys[Alphabets_Keys.index(Random_key)])
    Alphabets_Values.remove(Alphabets_Values[Alphabets_Values.index(Random_value)])
for an_item in Encription_Dict:
    key_file.write(an_item+" : "+Encription_Dict.get(an_item)+"\n")
