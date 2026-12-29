import hashlib
items = [
    "E9797568",
    "L5744809",
    "Y886360A",
    "Y8358859",
    "J8259892",
    "H0690521",
    "H336742A",
    "V6092306",
    "M8172353",
    "W4926695",
    "C4427740",
    "F3701278",
    "N8840618",
    "K4741188",
    "W638993A",
]


for i in range (len(items)):
    input_player_HKID = str(items[i]).encode()
    hashed_input_HKID = (hashlib.sha1(input_player_HKID)).hexdigest()
    print(hashed_input_HKID)