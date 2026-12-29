#Registration module of Chinese chess competition
#Author : Tam Hei Chit

#Import section
import os
import hashlib

#Constants
storage_path = os.getcwd()
storage_path = storage_path + r"\main\running_file\Registered_list.txt"
read_storage = open(storage_path,"r")
save_storage = open(storage_path,"a")
result_path = os.getcwd()
result_path = result_path + r"\main\running_file\Previous_result.txt"
read_result = open(result_path,"r")
max_player_per_school = 2
allowed_value_gender = ["M","F","Male","Female","m","f","male","female"]

#Variables initialization
input_player_name = ""
input_player_HKID = ""
input_player_school_name = ""
input_player_gender = ""
hashed_input_HKID = ""
seed_player_state = False
validation_flag = False
reg_rule_flag = False
output_package = []
registered_list = []

#Code section
def length_check(check_value,min_len,max_len):
    length = len(check_value)
    if length < min_len or length > max_len:
        return_text = ("Error : The length of this value should be between "+ str(min_len) +" and "+ str(max_len) +".")
        return [False, return_text]
    else:
        return_text = ("Pass length check")
        return [True, return_text]



def presence_check(check_value):
    length = len(check_value)
    if length == 0:
        return_text = ("Error : The field must contain value.")
        return [False, return_text]
    else:
        if check_value.isspace():
            return_text = ("Error : The field must contain value.")
            return [False, return_text]
        else:
            return_text = ("Pass presence check")
            return[True,return_text]
    


def type_check(check_value,type_code): ###code 0: latin alphabet and space //code 1: number
    if type_code == 0:
        if check_value.isascii() == True: 
            for i in range (len(check_value)):
                if check_value[i].isalpha() == False and check_value[i].isspace() == False: 
                    return_text = ("Error : The field only accept Latin alphabet and space")
                    return [False, return_text]
            return_text = ("Pass type check")
            return [True, return_text]
        else:
            return_text = ("Error : The field only accept Latin alphabet and space")
            return [False, return_text]
        
    elif type_code == 1:
        if check_value.isnumeric() == False:
            return_text = ("Error : The field only accept number(0-9)")
            return [False, return_text]
        else:
            return_text = ("Pass type check")
            return [True, return_text]



def parity_check(check_value):
    weight = [9,8,7,6,5,4,3,2]
    weighted_sum = 0
    check_digit_value = 0
    calculated_check_digit_value = 0
    check_value_list = list(check_value)
    remainder = 0

    for i in range(len(check_value_list)):
        try:
            check_value_list[i] = int(check_value_list[i])
        except:
            check_value_list[i] = check_value_list[i]

    if check_value_list[-1] == "A":
        check_value_list[-1] = 10
    elif type(check_value_list[-1]) == str:
        return_text = ("Please check your input")
        return[False,return_text]     

    check_digit_value = check_value_list.pop()
    if type(check_value_list[1]) != str:
        check_value_list[0] = int(ord(check_value_list[0]) - 55)
        check_value_list  = [36]+check_value_list
    else:
        check_value_list[0] = int(ord(check_value_list[0]) - 55)
        check_value_list[1] = int(ord(check_value_list[1]) - 55)

    for i in range(len(check_value_list)):
        if type(check_value_list[i]) != int:
            return_text = ("Please check your input")
            return[False,return_text]

    for i in range(len(check_value_list)):
        weighted_sum = weighted_sum + check_value_list[i]*weight[i]
    
    remainder = weighted_sum % 11
    if remainder == 0:
        calculated_check_digit_value = 0
    else:
        calculated_check_digit_value = 11 - remainder

    if calculated_check_digit_value != check_digit_value:
        return_text = ("Please check your input")
        return[False,return_text]
    else:
        return_text = ("Pass parity check")
        return[True,return_text]

def fixed_value_check(check_value,allowed_value):
    for i in range(len(allowed_value)):
        if check_value == allowed_value[i]:
            return_text = ("Pass fixed value check")
            return [True, return_text]
    return_text = ("Error : Field only accept specific value")
    return [False, return_text]



def bracket_remove(value_in):
    return value_in.replace("(", "").replace(")", "")

#Main

registered_list = read_storage.read()
registered_list = registered_list.splitlines()
for i in range(len(registered_list)):
    registered_list[i] = registered_list[i].strip("[]").split(", ")
    registered_list[i] = list(registered_list[i])
if len(registered_list) > 1 :
    registered_list.pop(0)

print(registered_list[0][2])
print(len(registered_list))

while reg_rule_flag == False:
    input_player_name = str(input("Please input your name: "))
    validation_flag = False
    while validation_flag == False:
        temp_presence = presence_check(input_player_name)
        temp_type = type_check(input_player_name,0)
        if temp_presence[0] and temp_type[0] == True:
            validation_flag = True
            break
        else:
            if temp_presence[0] == False:
                print(temp_presence[1])
            if temp_type[0] == False:
                print(temp_type[1])
            input_player_name = str(input("Please input your name again: "))

    input_player_gender = str(input("Please input your gender(male/female): "))
    validation_flag = False
    while validation_flag == False:
        temp_presence = presence_check(input_player_gender)
        temp_fixed = fixed_value_check(input_player_gender,allowed_value_gender)
        if temp_presence[0] and temp_fixed[0] == True:
            validation_flag = True
            break
        else:
            if temp_presence[0] == False:
                print(temp_presence[1])
            if temp_fixed[0] == False:
                print(temp_fixed[1])
        input_player_gender = str(input("Please input your gender again: "))

    input_player_HKID = str(input("Please input your HKID(you can input or don't input the bracket): "))
    input_player_HKID = bracket_remove(input_player_HKID.upper())
    validation_flag = False
    while validation_flag == False:
        if presence_check(input_player_HKID)[0] == True and input_player_HKID[-1] == ")":
            temp_length = length_check(input_player_HKID,10,11)
        else:
            temp_length = length_check(input_player_HKID,8,9)
        if temp_length[0] == True:
            temp_presence = presence_check(input_player_HKID)
            temp_parity = parity_check(input_player_HKID)
            if temp_presence[0] and temp_parity[0] == True:
                validation_flag = True
                break
            else:
                if temp_presence[0] == False:
                        print(temp_presence[1])
                if temp_parity[0] == False:
                    print(temp_parity[1])
        else:
            print(temp_length[1])
        input_player_HKID = str(input("Please input your HKID again: "))
        input_player_HKID = bracket_remove(input_player_HKID.upper())

    input_player_school_name = str(input("Please input your school name: "))
    validation_flag = False
    while validation_flag == False:
        temp_presence = presence_check(input_player_school_name)
        temp_type = type_check(input_player_school_name,0)
        if temp_presence[0] and temp_type[0] == True:
            validation_flag = True
            break
        else:
            if temp_presence[0] == False:
                print(temp_presence[1])
            if temp_type[0] == False:
                print(temp_type[1])
        input_player_school_name = str(input("Please input your school name again: "))

    input_player_HKID = bracket_remove(input_player_HKID)

    input_player_HKID = input_player_HKID.encode()
    hashed_input_HKID = (hashlib.sha1(input_player_HKID)).hexdigest()
    for i in range(len(registered_list)):
        if registered_list[i][2] == hashed_input_HKID:
            print("You have registered for the competition")
            print("Please type your information again")
            reg_rule_flag = False
            break
        else:
            reg_rule_flag = True            

    if reg_rule_flag == True:
        school_reg_count = 1
        for i in range(len(registered_list)):
            if registered_list[i][3] == input_player_school_name and school_reg_count <= max_player_per_school:
                school_reg_count = school_reg_count + 1
        if school_reg_count > max_player_per_school:
            reg_rule_flag = False
            print("The maximum number of participants from your school has been reached")
            print("Please type your information again")
        else:
            reg_rule_flag = True

result_list = read_result.read()
result_list = result_list.splitlines()
for i in range(len(result_list)):
    result_list[i] = result_list[i].strip("[]").split(", ")
    result_list[i] = list(result_list[i])
if len(result_list) > 1 :
    result_list.pop(0)

for i in range(len(result_list)):
    if result_list[i][2] == hashed_input_HKID:
        if int(result_list[i][4]) <= 4:
            seed_player_state = True

output_package = [input_player_name,input_player_gender,hashed_input_HKID,input_player_school_name,seed_player_state]
output_package = str(output_package).replace("'", "").replace("'", "")
save_storage.writelines("\n"+output_package)

read_storage.close()
save_storage.close()
read_result.close()