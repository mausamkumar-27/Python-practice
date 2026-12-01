raw_entries = [" Python @ 6 xp ", "invalid", "PYTHON@ 4 XP", " sql @ 2 xp ", "sql# 9 xp", "Java @ 8 xp", " python @ 1 xp "]
passing_score = 4
bonus_map = {"python": [6, 4, 5]}
filtered_entries=[i.strip() for i in raw_entries if "@" in i and i.lower().strip().endswith("xp")]
#print(filtered_entries)
filtered_entries2=[i.lower().strip().rstrip("xp") for i in filtered_entries]
#print(filtered_entries2)
has_python=any("python" in i for i in filtered_entries2)
if not has_python:
    filtered_entries2.append("python @ 0")
#print(filtered_entries2)
##print(tup_list)
tup_list = []
for i in filtered_entries2:
    parts = i.split("@")
    subject, *rest = parts
    subject = subject.strip()
    raw_xp = rest[0].strip() if rest else "0"
    tup_list.append((subject, int(raw_xp)))
#print(tup_list)
subjects=[i.strip() for i,j in tup_list]
if subjects.count("python")==0:
    tup_list.append(("python",0))
else:
    first_python_index=subjects.index("python")
#print(tup_list)
#print(first_python_index)
unique_set={i for i in subjects if i.isalpha()}
#print(unique_set)
unique_set.discard("java")
#print(unique_set)
my_dict={
    key:[int(j) for i,j in tup_list if key==i and int(j)>=passing_score] for key in sorted(unique_set) if any(sub==key and score>=passing_score for sub,score in tup_list)
}
#print(my_dict)
status_map={key:("PASS" if max([int(j) for i,j in tup_list if key==i])>=passing_score else "RETRY") for key in sorted(unique_set)}
#print(status_map)
default_bonus_map={**my_dict,**bonus_map}
#print(default_bonus_map)
default_bonus_map.setdefault("extra",[10])
print(default_bonus_map)
default_bonus_map.pop("extra")
print(default_bonus_map)