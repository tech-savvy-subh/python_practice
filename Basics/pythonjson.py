import json
x='{"age": 27, "name": "jishu", "prof": "SE"}'
y = json.loads(x) #json.loads() parses a valid JSON-formatted string and converts it into a corresponding
# #Python object (such as a dict, list, int, str, or bool).
print(y["age"])

z={
    "age": 27,
    "name": "Subh",
    "prof": "SE"
}
q=json.dumps(z) #converts a dict to a json formatted string
print(q)
print(type(q))

b = {
  "name": "John",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}
print(json.dumps(b,indent =4)) #prints json with indentation 4
print(json.dumps(b,indent=4, separators = (".", "="))) #there are two types of separators item and key
#item separator "," becomes "." and key separator ":" becomes "=" here

print(json.dumps(b, indent=4, sort_keys=True)) #print the output based on sorted keys alphabetically

