def find_pairs_of_numbers(num_list,n):
    count = 0
    for i in range(0,len(num_list)):
        for j in range(i+1, len(num_list)):
            if(num_list[i] + num_list[j]) == n:
                count+=1
            
    if count == 0:
        return 0
    else :
        return count

num_list=[3, 4, 1, 8, 5, 9, 0, 6]
n=22
print(find_pairs_of_numbers(num_list,n))
