running=True
list=[]
while running==True:
    options=["1.add task","2.view tasks","3.remove tasks","4.Quit"]
    for f in options:
        print(f)
    options=int(input("enter an option"))
    if options==1:
        print("enter a task")
        list.append(input())
    elif options==2:
        for l in list:
            print(l)
    elif options==3:
        chosen=(input("which option would you like to remove?"))
        list.remove(chosen)
    else:
        break