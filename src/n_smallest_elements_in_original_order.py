def first_n_smallest(number_list, n):
    
    if n == 0:
        return []
    
    list_ordered = sorted(number_list)[:n]
    smallest = []
    
    for number in number_list:
        if number in list_ordered:
            smallest.append(number)
            
            list_ordered.remove(number)
            
    return smallest