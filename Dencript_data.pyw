Encription_key = open('C:/Users/DELL/Desktop/Encription Algo/Encription_key.txt','r')
Encription_key_dict = {}
for x in range(92):
    Current_line=Encription_key.readline()
    Encription_key_dict[Current_line[4]] = Current_line[0]


Encription_key.close()
File_path = 'C:/Users/DELL/Desktop/Encription Algo/Test1.txt'

File_in_read_mode = open(File_path,'r')
Data = list(File_in_read_mode.read())
File_in_read_mode.close()

Encripted_data = ''

for a_character in Data:
    Encripted_data = Encripted_data + str(Encription_key_dict.get(a_character))







File_in_write_mode = open(File_path,'w')

File_in_write_mode.write(Encripted_data)







File_in_write_mode.close()