from tkinter import *

root=Tk()
root.title("Let start multiplying")
root.geometry("400x300")

lbl=Label(text="Multiply",fg="white",bg="pink",height=1,width=300)

number_lbl=Label(text="First number here!",bg="yellow")
number_entry=Entry()

number_lbl_1=Label(text="Second number here!",bg="yellow")
number_entry_1=Entry()

def display():
    num1=int(number_entry.get())
    num2=int(number_entry_1.get())

    answer=num1*num2

    global message
    message="Welcome to Multiply world!"
    greet="\nIf you multiply",num1,"with",num2,"the answer will be",answer

   
    text_box.insert(END,greet)
    text_box.insert(END,message)
    
text_box=Text(height=3)

btn=Button(text="Begin",command=display,height=1,bg="blue",fg="white")

lbl.pack()
number_lbl.pack()
number_entry.pack()
number_lbl_1.pack()
number_entry_1.pack()
btn.pack()
text_box.pack()

root.mainloop()