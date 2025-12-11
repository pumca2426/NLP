def write_textfile(file):
    file += '.txt'
    file = open(file,'w')
    while True :
        sent = input("Enter a paragraph :")
        if sent == '':
            break
        else:
            file.write(sent +'\n')
            print("Data stored Successfully of : ", file)
            file.close()
f = input("Enter file Name :")    
write_textfile(f)