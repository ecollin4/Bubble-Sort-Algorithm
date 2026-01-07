#Define List
list = [2, 10, 3, 4, 9, 4, 3, 1, 6, 0, 3, 4, 10]
#Bubble_sort alg
def bubble_sort(value_list):
    list_length = len(value_list)
    for v in range(list_length):
        for i, value in enumerate(value_list):
            if not i == 0:
                if value < value_list[i-1]:
                    value_list[i-1], value_list[i] = value_list[i], value_list[i-1]
        value_list = value_list
    
    return value_list


print(bubble_sort(list))