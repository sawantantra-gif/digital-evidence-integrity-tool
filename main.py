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

    evidence_id="EV"+ str(count_rows()+1).zfill(3)
    time=datetime.now().strftime("%Y-%m-%D %H-%M")
    file_name=os.path.basename(file_path)
    row=[evidence_id,file_name,file_path,time,investigator,hash_value]

    with open(REGISTER,"a") as file:
        writer=csv.writer(file)
        writer.writerow(row)

        print("Added successfully",evidence_id)



add_evidence("test.txt","Antra")


        

    



