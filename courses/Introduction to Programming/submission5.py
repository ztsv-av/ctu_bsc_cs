from tkinter import *

code = Tk()

code.title("Change Counter")

Label(code, text = "Enter the number of each coin type and hit 'Compute':", font=('​Helvetica', 14, 'bold')).grid(row=0, column=0, columnspan=4, padx=(10), pady=10)

# ensure that all entries are numbers otherwise can't enter a value
def only_numeric_input(n):
    #this is allowing all numeric input
    if n.isdigit():
        return True
    #this will allow backspace to work
    elif n=="":
        return True
    else:
        return False

# holders for each entry
Label(code, text = "Dollars:", font=('​Helvetica', 14)).grid(row=1,column=0)
dol=Entry(code, font=('​Helvetica', 14))
dol.grid(row=1, column=1)
dol.configure(validate="key",validatecommand=(code.register(only_numeric_input),'%P'))

Label(code, text = "Half-dollars:", font=('​Helvetica', 14)).grid(row=2,column=0)
hdol=Entry(code, font=('​Helvetica', 14))
hdol.grid(row=2, column=1)
hdol.configure(validate="key",validatecommand=(code.register(only_numeric_input),'%P'))

Label(code, text = "Quarters:", font=('​Helvetica', 14)).grid(row=3,column=0)
quart=Entry(code, font=('​Helvetica', 14))
quart.grid(row=3, column=1)
quart.configure(validate="key",validatecommand=(code.register(only_numeric_input),'%P'))

Label(code, text = "Dimes:", font=('​Helvetica', 14)).grid(row=4,column=0)
dime=Entry(code, font=('​Helvetica', 14))
dime.grid(row=4, column=1)
dime.configure(validate="key",validatecommand=(code.register(only_numeric_input),'%P'))

Label(code, text = "Nickels:", font=('​Helvetica', 14)).grid(row=5,column=0)
nick=Entry(code, font=('​Helvetica', 14))
nick.grid(row=5, column=1)
nick.configure(validate="key",validatecommand=(code.register(only_numeric_input),'%P'))

Label(code, text = "Pennies:", font=('​Helvetica', 14)).grid(row=6,column=0)
pen=Entry(code, font=('​Helvetica', 14))
pen.grid(row=6, column=1)
pen.configure(validate="key",validatecommand=(code.register(only_numeric_input),'%P'))


# holders for values for each entry
Label(code, text = "Dollar Value: $ ", font=('​Helvetica', 14)).grid(row=1,column=2)
dol_val=Entry(code, font=('​Helvetica', 14))
dol_val.grid(row=1, column=3)

Label(code, text = "Half-dollar Value: $ ", font=('​Helvetica', 14)).grid(row=2,column=2)
hdol_val=Entry(code, font=('​Helvetica', 14))
hdol_val.grid(row=2, column=3)

Label(code, text = "Quarter Value: $ ", font=('​Helvetica', 14)).grid(row=3,column=2)
quart_val=Entry(code, font=('​Helvetica', 14))
quart_val.grid(row=3, column=3)

Label(code, text = "Dime Value: $ ", font=('​Helvetica', 14)).grid(row=4,column=2)
dime_val=Entry(code, font=('​Helvetica', 14))
dime_val.grid(row=4, column=3)

Label(code, text = "Nickels Value: $ ", font=('​Helvetica', 14)).grid(row=5,column=2)
nick_val=Entry(code, font=('​Helvetica', 14))
nick_val.grid(row=5, column=3)

Label(code, text = "Pennies Value: $ ", font=('​Helvetica', 14)).grid(row=6,column=2)
pen_val=Entry(code, font=('​Helvetica', 14))
pen_val.grid(row=6, column=3)

Label(code, text = "Total Change Value: $ ", font=('​Helvetica', 14, 'bold')).grid(row=7,column=2)
total_val=Entry(code, font=('​Helvetica', 14, 'bold'))
total_val.grid(row=7, column=3)

btn_Quit = Button(text='Quit', command=code.destroy, font=('​Helvetica', 14, 'bold')).grid(row=8, column=4, padx=5, pady=5)

# compute total change value and value for each entry
def total_change():
    # insert 0 if no entry else compute value
    dol_val_f = 0 if dol.get()=='' else round(1.0 * int(dol.get()), 2)
    hdol_val_f = 0 if hdol.get()=='' else round(0.5 * int(hdol.get()), 2) if dol.get() else 0
    quart_val_f = 0 if quart.get()=='' else round(0.25 * int(quart.get()), 2) if dol.get() else 0
    dime_val_f = 0 if dime.get()=='' else round(0.1 * int(dime.get()), 2) if dol.get() else 0
    nick_val_f = 0 if nick.get()=='' else round(0.05 * int(nick.get()), 2) if dol.get() else 0
    pen_val_f = 0 if pen.get()=='' else round(0.01 * int(pen.get()), 2) if dol.get() else 0
    total_val_f = round(dol_val_f + hdol_val_f + quart_val_f + dime_val_f + nick_val_f + pen_val_f, 2)

    # delete any previous value and insert new one
    dol_val.delete(0, END)
    dol_val.insert(0, dol_val_f)
    hdol_val.delete(0, END)
    hdol_val.insert(0, hdol_val_f)
    quart_val.delete(0, END)
    quart_val.insert(0, quart_val_f)
    dime_val.delete(0, END)
    dime_val.insert(0, dime_val_f)
    nick_val.delete(0, END)
    nick_val.insert(0, nick_val_f)
    pen_val.delete(0, END)
    pen_val.insert(0, pen_val_f)
    total_val.delete(0, END)
    total_val.insert(0, total_val_f)

btn_Compute = Button(code, text='Compute', command=total_change, font=('​Helvetica', 14, 'bold')).grid(row=7, column=1, pady=5)

code.mainloop()