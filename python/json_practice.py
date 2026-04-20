import json
dict2 = {
    "id":1,
    "active":True,
    "skills":["python","Flask"],
    "details":None
}
json_str = json.dumps(dict2)
print(json_str)

changed_dict = json.loads(json_str)
print(type(changed_dict))
print(changed_dict)