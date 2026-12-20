from abc import ABC,abstractmethod
from pathlib import Path
import json

database="student_database.json"

data={
    "student":[]
}
if Path(database).exists():
    with open(database,"r") as f:
        content=f.read()
        data=json.loads(content)

def save():
    with open(database,"w") as f:
        json.dump(data,f,indent=4)
        print("data updated successfully")
        return

class Master(ABC):
    pass



class Student(Master):
    def register(self):
        name=input("name -")
        email=input("email -")
        id=input("student id -")
        for i in data['student']:
            if i["id"]==id:
                print("student with same id exists")
                return

        data['student'].append({
            "name":name,
            "email":email,
            "id":id
        })

        save()

    def details(self):
        id=input("enter id whose detail you want to see ")
        for i in data['student']:
            if i["id"]==id:
                print("name-",i["name"])
                print("email-",i["email"])
                print("id",i["id"])
                break
        else:
            print("student with such id do not exists")


obj=Student()

#taking user input for choice making
print("enter choice 1 if you want to register new student")
print("enter  choice 2 if you want to see detail of existing student")

choice=int(input())

if choice==1:
    obj.register()
elif choice==2:
    obj.details()
else:
    print("enter valid number")

