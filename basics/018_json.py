import json

myjson = '{"fruit1":"apple" , "fruit2" :"bananan", "fruit3":"cherry"}'
print(type(myjson))
y = json.loads(myjson)
print(type(y))
print(y)
print(y["fruit1"])

# If you have a Python object, you can convert it into a JSON string by using the json.dumps() method.

x = {
    "name" : "Steve",
    "age" : "28",
    "country":"america"
}

print(type(x))

x_new = json.dumps(x)
print(x_new)
print(type(x_new))

# with indentation
x_new = json.dumps(x,indent=1)
print(x_new)
z = {
    "name":"Steve",
    "age":"28",
    "address": {
        "country":"america",
        "State": "Texas",
        "city":"Austin"
    }
}
z_json = json.dumps(z, indent=1,sort_keys=True)
print(z_json)