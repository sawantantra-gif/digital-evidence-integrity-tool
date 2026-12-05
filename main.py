import hashlib
import csv
import os
from datetime import datetime

REGISTER = "register.csv"

def get_hash(file_path):
    with open(file_path,"rb") as file:
        data=file.read()
        return hashlib.sha256(data).hexdigest()

def count_rows():
    try:
        with open(REGISTER,"r") as file:
           rows=list(csv.reader(file))
           return(len(rows))
    except FileNotFoundError:
        return 0

def add_evidence(file_path,investigator):
    try:
        hash_value=get_hash(file_path)
    except FileNotFoundError:
        print("File not Found!!")
        return

    evidence_id="EV-"+ str(count_rows()+1).zfill(3)
    time=datetime.now().strftime("%Y-%m-%d %H-%M")
    file_name=os.path.basename(file_path)
    row=[evidence_id,file_name,file_path,time,investigator,hash_value]

    with open(REGISTER,"a",newline="") as file:
        writer=csv.writer(file)
        writer.writerow(row)

        print("Added successfully",evidence_id)

def verify_evidence(evidence_id):
        try:
            file=open(REGISTER,"r") 
        except FileNotFoundError:
            print("Register is empty")
            return

        reader=csv.reader(file)

        for row in reader:
            if row[0]==evidence_id:
                saved_hash=row[5]
                try:
                    new_hash=get_hash(row[2])
                except FileNotFoundError:
                    print("File is missing!")
                    file.close()
                    return

                if saved_hash==new_hash:
                    print("Evidence is intact.")
                else:
                    print("WARNING!! Evidence was modified.")
                file.close()
                return

        file.close()
        print("Evidence ID not found.")

def view_register():
    try:
        file=open(REGISTER,"r") 
    except FileNotFoundError:
        print("Register is empty")
        return

    reader=csv.reader(file)
    for row in reader:
        print(row[0], "|",row[1], "|",row[3], "|",row[4])
    file.close()

def main():
    while True:
        print("---------WELCOME---------")
        print("1.Add Evidence.")
        print("2.Verify Evidence.")
        print("3.View Register.")
        print("4.Exit")

        choice=input("Choose(1,2,3,4): ")

        if choice=="1":
            path=input("File path: ")
            name=input("Investigator name: ")
            add_evidence(path,name)
        elif choice=="2":
            verify_evidence(input("Evidence ID: "))
        elif choice=="3":
            view_register()
        elif choice=="4":
            print("Goodbye")
            break
        else:
            print("Wrong choice try again!")

main()




        

    



