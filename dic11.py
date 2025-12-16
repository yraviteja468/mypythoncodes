'''camera={"sony":200,"nikon":500,"camon":600}
print(camera)
camera["sony"]=500
print(camera)
print(camera.values())
print(camera.pop("nikon"))
print(camera)
print(camera.clear())
print(camera)'''

students={
    "classA":["John","Ravi","Teja"],
    "classB":["Ramu","Shantu"]
}
print(students["classA"])
print(students["classA"][1])

students_marks={
    "Ravi":[25,56,89],
    "Teja":[86,74,45]
}
print(students_marks)
print(students_marks["Ravi"][2])
students_marks["David"]=(75,85,66)
print("After adding David:",students_marks)
print(students_marks)
marks_list=list(students_marks["Ravi"])
marks_list[0]=95
students_marks["Ravi"]=tuple(marks_list)
print("After updating Alice:",students_marks)
