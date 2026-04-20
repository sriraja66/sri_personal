students = [
 {"name": "Ravi", "score": 85},
 {"name": "Meena", "score": 92},
 {"name": "Kiran", "score": 78}
]
max_mark =0
for i in students:
    if i["score"] > max_mark:
        max_mark = i["score"]
        top_student = i["name"]
print(top_student,max_mark)