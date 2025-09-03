def ask_name() :
    name = ""
    while len(name) <= 1 :
        name = input("Välj ett namn på minst 2 tecken ")
    return name
        
name = ask_name()

print(name)