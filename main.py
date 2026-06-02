from pathlib import Path

print("Press: ")
print("1 for Creating a Folder")
print("2 for Renaming a Folder")
print("3 for Deleting a Folder")
print("4 for Reading a Folder")
print("5 for Check Current Dir")
print("6 for Creating a File")
print("7 for Reading a File")
print("8 for Updating a File")
print("9 for Deleting a File")

def create_folder():
    print("creating a folder")
    name = input("Enter a folder name: ")
    if not Path(name).exists():
        Path(name).mkdir()
        print(f"{name} Folder Created!")
    else:
        print(f"{name} Folder already exists")

def rename_folder():
    name = input("Folder to be Renamed: ")
    if Path(name).exists():
        prev_name = Path(name)
        rename = input(f"Rename of the Folder {name}: ")
        prev_name.rename(rename)
        print(f"Folder Renammed Completed! From {name} to {rename}")
    else:
        print(f"{name} Folder doesn not exists")

def delete_folder():
    name = input("Folder to Delete: ")
    if Path(name).exists():
        Path(name).rmdir()
        print(f"{name} Folder Deleted!")
    else:
        print(f"{name} Folder doesn not exists")

def read_file_folder():
    p = Path("")
    items = list(p.rglob('*'))
    for i, v in enumerate(items):
        print(f"{i + 1} : {v}")

def create_text_file():
    try:
        read_file_folder()
        name = input("please tell your file name :- ")
        p = Path(name)
        if not p.exists():
            with open(name,"w") as fs:
                data = input("Write what you want in this file :- ")
                fs.write(data)
            print("file cerated successfully")
        else:
            print("sorry this name file already exist ")
    except Exception as err:
        print(f"An error occured as {err}")

def read_file():
    try:
        read_file_folder()
        name = input("please tell your file name:- ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(name,'r') as fs:
                content = fs.read()
                print("Your file content is :- ")
                print(content)
        else:
            print("sorry no such file exist")
    
    except Exception as err:
        print(f"An error occured as {err}")

def update_file():
    try:
        read_file_folder()
        name = input("please tell your file name : ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("options ")
            print("1. For renaming the file")
            print("2. For appending something in the file ")
            print("3. For overwriting the file content ")
            choice = int(input("tell your choice : "))

            if choice == 1:
                new_name = input("tell your new name with extension :- ")
                new_p = Path(new_name)
                if not new_p.exists():
                    p.rename(new_p)
                    print("your file nanme is changed successfully")
        
                else:
                    print("sorry This name already exist")\
            
            if choice == 2:
                with open(name,'a') as fs:
                    data = input("what you want to append : ")
                    fs.write(" "+ data)
                print("Data appended successfully ")

            if choice == 3:
                with open(name,'w') as fs:
                    data = input("what you want to overwrite : ")
                    fs.write(data)
                print("Data changed successfully ")
    except Exception as err:
        print(f"An error occured as {err}")

def delete_text_file():
    try:
        read_file_folder()
        name = input("tell your file name with extension : ")
        p = Path(name)
        if p.exists() and p.is_file():
            p.unlink()
            print("file Deleted successfully")
        else:
            print("sorry no such file exist")
    
    except Exception as err:
        print(f"An error occured as {err}")

intent = int(input("Choose an Option: "))
if intent == 1:
    create_folder()
elif intent == 2:
    rename_folder()
elif intent == 3:
    delete_folder()
elif intent == 4:
    read_file_folder()
elif intent == 5:
    print(Path.cwd())
elif intent == 6:
    create_text_file()
elif intent == 7:
    read_file()
elif intent == 8:
    update_file()
elif intent == 9:
    delete_text_file()
else:
    print("Invalid Option")