from collections import defaultdict

def parse(file_path: str):
    file = open(file_path, "r")
    content = file.read()
    content_arr = content.split()
    return content_arr


result = parse("day_1_input.txt")

frequency_dict = defaultdict(int)

for key in result:
    frequency_dict[int(key)] += 1

# okay so now we have key and how many times it occurs. 
# can we turn it into a list and sort it based 

items = frequency_dict.items()
print(items)

sorted_list = sorted(frequency_dict.items(), key=lambda item: item[1])

print("======= THREE MOST COMMON ======")
print(sorted_list[-1], sorted_list[-2], sorted_list[-3])
print("product", sorted_list[-1][0] *  sorted_list[-2][0] *  sorted_list[-3][0])

print("======= THREE LEAST COMMON ======")
print(sorted_list[0], sorted_list[1], sorted_list[2])
print("product", sorted_list[0][0] *  sorted_list[1][0] *  sorted_list[2][0])



