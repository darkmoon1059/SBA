#Processing module of Chinese chess competition
#Author : Tam Hei Chit

#Import section
import os
import math

#Constants
storage_path = os.getcwd() + r"\main\running_file\Registered_list.txt"
for_knockout_path = os.getcwd() + r"\main\running_file\Participant_list.txt"
read_storage = open(storage_path,"r")
write_storage = open(storage_path,"a")
update_for_knockout = open(for_knockout_path,"w")

registered_list = read_storage.read()
registered_list = registered_list.splitlines()
for i in range(len(registered_list)):
    registered_list[i] = registered_list[i].strip("[]").split(", ")
    registered_list[i] = list(registered_list[i])
    registered_list[i] = registered_list[i] + [True]
registered_list.pop(0)

#Variables initialization
number_of_register = len(registered_list)
placehold_num = 0


#Code section
while math.log2(number_of_register + placehold_num) % 1 != 0 :
    placehold_num = placehold_num + 1

for i in range (placehold_num):
    registered_list = registered_list + [["Bye","Place_Holder","Place_Holder","Place_Holder",False,False]]

update_for_knockout.write(str(registered_list).replace(", [","\n[").replace("'","").replace("[[","[").replace("]]","]"))