cricket_items={
    "bat":10100,"ball":100,"pads":1000,"helmet":500,"kit":20200
}
print(cricket_items)
cricket_items["gloves"]=800
print(cricket_items)
cricket_items["bat"]=10000
print(cricket_items)
cricket_items.pop("gloves")
print(cricket_items)
print("items",cricket_items.keys())
print("prices",cricket_items.values())

friends={
    "friend1":{
        "name":"ravi",
        "subject":"python",
        "food":"biriyani"
    },
    "friend2": {
        "name": "teja",
        "subject": "MYSQL",
        "food": "oats",
    }
}
print(friends)
print("ravi farviote food is",friends["friend1"]["food"])