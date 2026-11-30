from functools import reduce
raw_orders = [" Pen | 3 units ", "bad_entry", "PEN| 4 UNITS", " Book | 2 units ", "book: 5 units", "Pencil | 10 units", " pen | 1 units "]
min_qty = 3
filtered_orders=[i.strip() for i in raw_orders if "|" in i and i.strip().lower().endswith("units")]
#print(filtered_orders)
filtered_orders2=[i.strip().lower().replace("units","") for i in filtered_orders]
#print(filtered_orders2)
'''list_orders=[]
for i in filtered_orders2:
    item,qty=i.split("|")
    list_orders.append([item.strip(),int(qty)])
print(list_orders)'''
"""list_orders=[(item.strip(),int(qty))  for i in filtered_orders2 for item,qty in i.split("|")]
print(list_orders)"""
list_orders=[(i.split("|")[0].strip(),int(i.split("|")[1].strip())) for i in filtered_orders2]
#print(list_orders)
check_list=tuple(i for i,j in list_orders)
#print(check_list)
if check_list.count("pen")==0:
    list_orders.append(("pen",0))
else:
    pen_index=check_list.index("pen")
#print(list_orders)
#print(pen_index)
unique_set={i for i in check_list if i.isalpha()}
#print(unique_set)
unique_set.discard("pencil")
#print(unique_set)
my_dict={key:[int(j) for i,j in list_orders if int(j)>=min_qty and key==i]
    for key in sorted(unique_set)
}
#print(my_dict)
my_dict.setdefault("sample",[2])
#print(my_dict)
my_dict.pop("sample")
#print(my_dict)
def recursive_sum_squares(nums):
    if len(nums)==1:
        return nums[0]**2
    elif len(nums)==0:
        return 0
    else:
        return nums[0]**2 +recursive_sum_squares( nums[1:])
square_list=[recursive_sum_squares(i) for i in my_dict.values()]
#print(square_list)
tup=tuple(zip(sorted(unique_set),square_list))
#print(tup)
total=reduce(lambda x,y:x+int(y[1]),tup,0)
#print("Total Sum:",total)
final_list=[]
for i,j in tup:
    final_list.append(f"{i.upper()}:{j}")
print(my_dict)
print("Total: ",total)
print("Summary: ",final_list)