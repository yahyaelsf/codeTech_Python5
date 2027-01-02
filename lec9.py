while True:
    test = """
    1- create file
    2- add to file
    3- edit file
    4- read File 
    """
    ope = input("Enter Your operation :")
    if ope == "1" :
        file = open("data.txt" , "x")
        file.close()
    elif ope == "2" :
        new_data = input("Enter New data :")
        file = open("data.txt" , "a")
        file.write(new_data + "\n")
        file.close()
    elif ope == "3" :
        edit_value = input("Enter edit Value :")
        lines = []
        file = open("data.txt" , "r")
        lines = file.readlines()
        file.close()
        if edit_value in lines :
            indx = lines.index(edit_value)
            new_val = input("Enter New Value :")
            lines[indx] = new_val
            file = open("data.txt" , "w")
            file.writelines(lines)
            file.close()
        else :
            print("value not found :")
    elif ope == "4":
        try : 
            file = file("data.txt" , "r")
            print(file.read())
            file.close()
        except :
            print("File Not exist")
    else : 
        print("Error in choise ")







