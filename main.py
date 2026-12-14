donation = {
    'amir' : 20,
    'sara' : 800,
    'ali' : 12,
    'hasan' : 9
}

def get_key_with_value (val, my_dict) :
    k_ey =""
    find_this_key = False
    for key, value in my_dict.items():
        if val == value :
            k_ey = key
            find_this_key = True
    if find_this_key :
        return k_ey
    else :
        return "NON"

res = get_key_with_value(12, donation)
print(res)