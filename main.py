from pathlib import Path
import os

def read_file_and_folder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f"{i+1} : {items}")




def create_file():
    try:
        read_file_and_folder()
        name = input("Please tell your file name :- ")
        p = Path(name)
        if not p.exists():
            with open(p, 'w') as fs:
                data = input("What you want to write in this file :- ")
                fs.write(data)
            print('FILE CREATED SUCCESSFULLY')
        else:
            print("File already exist")
    except Exception as e:
        print(f"An error occured as {e}")

def read_file():
    try:
        read_file_and_folder()
        name = input("Which file you want to read :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p, 'r') as fs:
                print(fs.read())
            print('FILE READ SUCCESSFULLY')
        else:
            print('File does not exist')
    except Exception as e:
        print(f"An error occured as {e}")

def update_file():
    try:
        read_file_and_folder()
        name = input("Tell which file you want to update :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("Press 1 for changing the name of your file :- ")
            print("Press 2 for overwriting the data of your file :- ")
            print("Press 3 for appending some content in your file :- ")

            res = int(input('Tell your response :- '))

            if res == 1:
                name2 = input("Tell your new file name :-")
                p2 = Path(name2)
                p.rename(p2)
                print("FILE NAME HAS BEEN CHANGED SUCCESSFULLY")
            elif res == 2:
                with open(p, 'w') as fs:
                    data = input("Tell what you want to write this is overwrite the data :- ")
                    fs.write(data)
                    print("FILE DATA HAS BEEN OVERWRITTEN SUCCESSFULLY")
            elif res == 3:
                with open(p, 'a') as fs:
                    data = input("Tell what you want to append in this file :- ")
                    fs.write(data)
                    print("FILE DATA HAS BEEN APPENDED SUCCESSFULLY")
            else:
                print('INVALID RESPONSE')
    except Exception as e:
        print(f"An error occured as {e}")

def delete_file():
    try:
        read_file_and_folder()
        name = input("Tell which file you want to delete :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
        else:
            print('FILE DOES NOT EXIST')

    except Exception as e:
        print(f"An error occured as {e}")




print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deleting a file")

check = int(input("Please enter your response :- "))

if check == 1:
    create_file()

elif check == 2:
    read_file()

elif check == 3:
    update_file()
    
elif check == 4:
    delete_file()