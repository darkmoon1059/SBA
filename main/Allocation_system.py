#Processing module of Chinese chess competition
#Author : Tam Hei Chit

#Import section
import os
import math
import random

#Constants
for_knockout_path = os.getcwd() + r"\main\running_file\Participant_list.txt"
read_for_knockout = open(for_knockout_path,"r")
player_list = read_for_knockout.read()
player_list = player_list.splitlines()
for i in range(len(player_list)):
    player_list[i] = player_list[i].strip("[]").split(", ")
    player_list[i] = list(player_list[i])
    player_list[i].pop(1)
    player_list[i].pop(1)
    if player_list[i][2] == "True":
        player_list[i][2] = True
    else:
        player_list[i][2] = False
    if player_list[i][3] == "True":
        player_list[i][3] = True
    else:
        player_list[i][3] = False
max_attempts = 10

#Variables initialization
sequence_list = []
rule_not_pass = True
player_list_temp = player_list.copy()

#Code section
def have_bvb(check_list):
    for i in range(0, len(check_list), 2):
        if check_list[i][3] == False and check_list[i + 1][3] == False:
            return True
    return False

def same_school_vs(check_list, avoid_round):
    size = 2 ** avoid_round
    for i in range(0, len(check_list), size):
        schools = []
        for j in range(i, i + size):
            if check_list[j][3] == True:
                current_school = check_list[j][1]
                for k in range(len(schools)):
                    if schools[k] == current_school:
                        return True
                schools.append(current_school)
    return False

def knockout_weight(k_list):
    weight = []
    num_seed = 0
    num_norm = 0
    num_bye = 0
    weight_sum_seed = 0.85
    weight_sum_norm = 0.14
    weight_sum_bye = 0.01

    for i in range(len(k_list)):
        if k_list[i][2] == True and k_list[i][3] == True:
            num_seed += 1
        elif k_list[i][2] == False and k_list[i][3] == True:
            num_norm += 1
        elif k_list[i][2] == False and k_list[i][3] == False:
            num_bye += 1

    for i in range(len(k_list)):
        if k_list[i][2] == True and k_list[i][3] == True:
            weight.append(weight_sum_seed / num_seed)
        elif k_list[i][2] == False and k_list[i][3] == True:
            weight.append(weight_sum_norm / num_norm)
        elif k_list[i][2] == False and k_list[i][3] == False:
            weight.append(weight_sum_bye / num_bye)
    return weight

def random_pick(weight_list):
    total_weight = sum(weight_list)
    ran = random.random()
    cumulative = 0
    for i in range(len(weight_list)):
        cumulative = cumulative + weight_list[i] / total_weight
        if ran <= cumulative:
            return i

def iteration_knockout(sequence_list):
    comp_round = int(math.log2(len(sequence_list)))
    original_list = []
    iterated_list = []
    original_list = original_list + [sequence_list.pop(0)]
    for i in range(comp_round):
        iterated_list = []
        iterated_list = ["null"] * (2 ** (i + 1))
        ran = random.random()
        for j in range(len(original_list)):
            if ran < 0.5 :
                iterated_list[j * 2] = original_list[j]
            elif ran >= 0.5 :
                iterated_list[j * 2 + 1] = original_list[j]
        for j in range(len(iterated_list)):
            if iterated_list[j] == "null":
                iterated_list[j] = sequence_list.pop(0)
        original_list = iterated_list
    return original_list

while rule_not_pass and attempts < max_attempts:
    attempts += 1
    sequence_list = []
    player_list_temp = player_list.copy()

    for i in range(len(player_list_temp)):
        weight_list = knockout_weight(player_list_temp)
        ran = random_pick(weight_list)
        sequence_list.append(player_list_temp.pop(ran))

    result = iteration_knockout(sequence_list)
    rule_not_pass = have_bvb(result) or same_school_vs(result, round(math.log2(len(player_list))*0.25))

for i in range(len(result)):
    if result[i][2] == True:
        result[i][2] = "* "
    else:
        result[i][2] = " "

for i in range (len(result)):
    if result[i][3] == True:
        result[i] = result[i][0] + result[i][2] +"(" + result[i][1] + ")"
    else:
        result[i] = result[i][0]
match = 1

print("Round 1 :")
for i in range (0,len(result),2):
    print("    Match " + str(match) + " : " + result[i] + "\n              vs    \n" + "              "+result[i+1]+"\n")
    match = match + 1
print("Participant marked with * are seeded players.")
print("The school represented by each participant is indicated in parentheses.")