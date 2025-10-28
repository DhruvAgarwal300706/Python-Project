from tkinter import *
import tkinter as Tk 
import mysql.connector as sq
from tkinter import messagebox
from tkinter import ttk


def createNewWindow22():
    def delete_record():
        patient_id = entry.get()

        if not patient_id:
            messagebox.showerror("Error", "Please enter a patient ID.")
        else:
            result = messagebox.askquestion("Confirm Delete", "Are you sure you want to delete the data?")
            if result == "yes":
                delete(int(patient_id))
                messagebox.showinfo("Success", "Doctor record deleted successfully!")

    new_window = Tk.Tk()
    new_window.title("Delete Records")
    new_window.configure(bg="#EFEFEF")
    new_window.geometry("800x600")

    heading_label = Tk.Label(new_window, text="Delete Records", bg="#3498DB", fg="white", bd=10, font=("Arial", 24, "bold"))
    heading_label.pack(pady=20)

    form_frame = Tk.Frame(new_window, bg="#EFEFEF")
    form_frame.pack(pady=50)

    label = Tk.Label(form_frame, text="Enter Patient ID", bg="#EFEFEF", fg="#333333", bd=10, font=("Arial", 14))
    label.grid(row=0, column=0, sticky="e", padx=10, pady=10)

    entry = Tk.Entry(form_frame, bd=5, font=("Arial", 14))
    entry.grid(row=0, column=1, padx=10, pady=10)

    delete_button = Tk.Button(new_window, text="Delete", bg="#7F7FFF", fg="black", font=("Arial", 16, "bold"),
                              relief="flat", activebackground="#5F5FD3", command=delete_record)
    delete_button.place(x=330, y=250, width=140, height=40)

    new_window.mainloop()

def delete(doctor_id):
    mydb = sq.connect(host="localhost", user="root", password="1234")
    mycursor = mydb.cursor()
    mycursor.execute("use Patient_Record")
    print("____________________________________________________________________________________________________")
    mycursor.execute("DELETE FROM doctors_data WHERE D_ID={}".format(doctor_id))
    print("   DOCTOR ID DELETED SUCCESSFULLY   ")
    mydb.commit()
    print("____________________________________________________________________________________________________")

def search_doctor():
    doctor_id = search_entry.get()
    try:
        doctor_id = int(doctor_id)
    except ValueError:
        messagebox.showerror("Error", "Invalid Doctor ID. Please enter a valid number.")
        return

    mydb = sq.connect(host="localhost", user="root", password="1234")
    mycursor = mydb.cursor()
    mycursor.execute("use Patient_Record")
    mycursor.execute("select * from doctors_data where D_ID=%s", (doctor_id,))
    data = mycursor.fetchone()
    mydb.commit()

    if data:
        result = f"Search Result:\nDoctor ID: {data[0]}\nDoctor Name: {data[1]}\nAge: {data[2]}\nSpecialist: {data[3]}\nWorking Hours: {data[4]}\nSalary: {data[5]}"
        messagebox.showinfo("Search Result", result)
    else:
        messagebox.showinfo("Search Result", "Doctor ID not found.")

def serch_doc():
    new_window = Tk.Tk()
    new_window.title("Search Data")
    new_window.configure(bg="#EFEFEF")
    new_window.geometry("800x600")

    heading_label = Label(new_window, text="Search Data", bg="#3498DB", fg="white", bd=10, font=("Arial", 24, "bold"))
    heading_label.pack(pady=20)

    form_frame = Frame(new_window, bg="#EFEFEF")
    form_frame.pack(pady=100)

    search_label = Label(form_frame, text="Enter Doctor ID to be searched", bg="#EFEFEF", fg="#333333", bd=10, font=("Arial", 14))
    search_label.grid(row=0, column=0, sticky="e", padx=10, pady=10)

    global search_entry
    search_entry = Entry(form_frame, bd=5, font=("Arial", 14))
    search_entry.grid(row=0, column=1, padx=10, pady=10)

    search_button = Button(new_window, text="Search", bg="#7F7FFF", fg="black", font=("Arial", 16, "bold"), relief="flat", command=search_doctor)
    search_button.place(x=45, y=500)

    new_window.mainloop()


def add_doctor():
    new_window = Tk.Tk()
    new_window.title("Add Doctor Record")
    new_window.configure(bg="#EFEFEF")
    new_window.geometry("800x600")

    heading_label = Tk.Label(new_window, text="Add Doctor Record", bg="#3498DB", fg="white", bd=10, font=("Arial", 24, "bold"))
    heading_label.pack(pady=20)

    form_frame = Tk.Frame(new_window, bg="#EFEFEF")
    form_frame.pack(pady=50)

    labels = [
        "Doctor ID:", "Doctor Name:", "Doctor's Age:", "Specialist:", "Working Hours:", "Salary:"
    ]
    entries = []
    for i, label_text in enumerate(labels):
        label = Tk.Label(form_frame, text=label_text, bg="#EFEFEF", fg="#333333", font=("Arial", 14, "bold"))
        label.grid(row=i, column=0, sticky="e", padx=10, pady=10)

        entry = Tk.Entry(form_frame, bd=5, font=("Arial", 14))
        entry.grid(row=i, column=1, padx=10, pady=10)
        entries.append(entry)

    def submit_doctor_record():
        D_ID = int(entries[0].get())
        D_Name = entries[1].get()
        age = int(entries[2].get())
        specialist = entries[3].get()
        working_hours = entries[4].get()
        salary = int(entries[5].get())

        # SQL connection and insertion code
        mydb = sq.connect(host="localhost", user="root", password="1234")
        mycursor = mydb.cursor()
        mycursor.execute("use Patient_Record")

        # Check if the table 'doctors_data' exists, if not, create the table with appropriate columns
        mycursor.execute("""
            CREATE TABLE IF NOT EXISTS doctors_data (
                D_ID INT PRIMARY KEY,
                D_Name VARCHAR(255),
                age INT,
                specalist VARCHAR(255),
                working_hours VARCHAR(255),
                salary INT
            )
        """)

        query = "INSERT INTO doctors_data (D_ID, D_Name, age, specalist, working_hours, salary) VALUES (%s, %s, %s, %s, %s, %s)"
        data = (D_ID, D_Name, age, specialist, working_hours, salary)
        mycursor.execute(query, data)
        mydb.commit()

        # Show a message box when the record is added successfully
        messagebox.showinfo("Success", "Doctor record added successfully!")

    submit_button = Tk.Button(new_window, text="Submit", bg="#27AE60", fg="white", font=("Arial", 16, "bold"), relief="flat", activebackground="#229954", command=submit_doctor_record)
    submit_button.place(x=400, y=480)

    back_button = Tk.Button(new_window, text="Back", bg="#95A5A6", fg="white", font=("Arial", 16, "bold"), relief="flat", activebackground="#7F8C8D", command=new_window.destroy)
    back_button.place(x=400, y=530)

    new_window.mainloop()

def display_doctor():
    mydb = sq.connect(host="localhost", user="root", password="1234")
    mycursor = mydb.cursor()
    mycursor.execute("use Patient_Record")
    mycursor.execute("select * from doctors_data")
    data = mycursor.fetchall()

    display_window = Tk.Tk()
    display_window.title("Doctor Data Display")
    display_window.geometry("800x600")

    listbox = ttk.Treeview(display_window)
    listbox.pack(expand=True, fill=Tk.BOTH)

    scrollbar = Tk.Scrollbar(display_window, orient=Tk.VERTICAL, command=listbox.yview)
    scrollbar.pack(side=Tk.RIGHT, fill=Tk.Y)

    listbox.config(yscrollcommand=scrollbar.set)
    
    listbox['columns'] = ("Doctor ID", "Doctor Name", "Age", "Specialist", "Working Hours", "Salary")
    listbox.column("#0", width=0, stretch=Tk.NO)
    listbox.column("Doctor ID", anchor=Tk.W, width=100)
    listbox.column("Doctor Name", anchor=Tk.W, width=180)
    listbox.column("Age", anchor=Tk.W, width=80)
    listbox.column("Specialist", anchor=Tk.W, width=160)
    listbox.column("Working Hours", anchor=Tk.W, width=160)
    listbox.column("Salary", anchor=Tk.W, width=120)

    listbox.heading("#0", text="", anchor=Tk.W)
    listbox.heading("Doctor ID", text="Doctor ID")
    listbox.heading("Doctor Name", text="Doctor Name")
    listbox.heading("Age", text="Age")
    listbox.heading("Specialist", text="Specialist")
    listbox.heading("Working Hours", text="Working Hours")
    listbox.heading("Salary", text="Salary")

    for doctor in data:
        listbox.insert("", Tk.END, values=doctor)

    mydb.commit()

def insert_patient_record(P_ID, P_Name, age, Disease, Incharge, Fees):
    mydb = sq.connect(host="localhost", user="root", password="1234")
    mycursor = mydb.cursor()
    mycursor.execute("use Patient_Record")
    mycursor.execute("insert into Hospital(P_ID, P_Name, age, Disease, Incharge, Fees) values('%d', '%s', '%d', '%s', '%s', '%d')" % (P_ID, P_Name, age, Disease, Incharge, Fees))
    messagebox.showinfo("Success", "Patient record added successfully")
    mydb.commit()

def load_doctors():
    # SQL connection and query to fetch doctors' names
    mydb = sq.connect(host="localhost", user="root", password="1234")
    mycursor = mydb.cursor()
    mycursor.execute("use Patient_Record")
    mycursor.execute("SELECT D_Name FROM doctors_data")
    doctors = [doctor[0] for doctor in mycursor.fetchall()]
    mydb.close()
    return doctors

def add_patient():
    def submit_patient_record():
        patient_id = entries[0].get()
        patient_name = entries[1].get()
        patient_age = entries[2].get()
        disease_name = entries[3].get()
        incharge_doctor = incharge_doctor_combobox.get()  # Get selected doctor from the Combobox
        patient_fees = entries[5].get()

        empty_fields = []
        if not patient_id:
            empty_fields.append("Patient ID")
        if not patient_name:
            empty_fields.append("Patient Name")
        if not patient_age:
            empty_fields.append("Patient's Age")
        if not disease_name:
            empty_fields.append("Disease name")
        if incharge_doctor == "Select Doctor":  # Check if the user has not selected any doctor
            empty_fields.append("Incharge Doctor")
        if not patient_fees:
            empty_fields.append("Patient's Fees")

        if empty_fields:
            messagebox.showerror("Error", f"Please enter values for the following fields:\n{', '.join(empty_fields)}")
        else:
            insert_patient_record(int(patient_id), patient_name, int(patient_age), disease_name, incharge_doctor, int(patient_fees))

    def go_back():
        if any(entry.get() for entry in entries):
            messagebox.showwarning("Warning", "Please clear all fields before going back.")
        else:
            new_window.destroy()

    new_window = Tk.Tk()
    new_window.title("Add Patient Record")
    new_window.configure(bg="#EFEFEF")
    new_window.geometry("800x600")

    heading_label = Tk.Label(new_window, text="Add Patient Record", bg="#3498DB", fg="white", bd=10, font=("Arial", 24, "bold"))
    heading_label.pack(pady=20)

    form_frame = Tk.Frame(new_window, bg="#EFEFEF")
    form_frame.pack(pady=50)

    labels = [
        "Patient ID:", "Patient Name:", "Patient's Age:", "Disease name:", "Incharge Doctor:", "Patient's Fees:"
    ]
    entries = []
    for i, label_text in enumerate(labels):
        label = Tk.Label(form_frame, text=label_text, bg="#EFEFEF", fg="#333333", font=("Arial", 14, "bold"))
        label.grid(row=i, column=0, sticky="e", padx=10, pady=10)

        entry = Tk.Entry(form_frame, bd=5, font=("Arial", 14))
        entry.grid(row=i, column=1, padx=10, pady=10)
        entries.append(entry)

    # Load the list of doctors
    doctors = load_doctors()

    # Create a Combobox to select the incharge doctor
    incharge_doctor_combobox = ttk.Combobox(form_frame, values=doctors, state="readonly")
    incharge_doctor_combobox.set("Select Doctor")
    incharge_doctor_combobox.grid(row=4, column=1, padx=10, pady=10)

    submit_button = Tk.Button(new_window, text="Submit", bg="#27AE60", fg="white", font=("Arial", 16, "bold"),
                           relief="flat", activebackground="#229954", command=submit_patient_record)
    submit_button.place(x=400, y=480)

    back_button = Tk.Button(new_window, text="Back", bg="#95A5A6", fg="white", font=("Arial", 16, "bold"),
                         relief="flat", activebackground="#7F8C8D", command=go_back)
    back_button.place(x=400, y=530)

    new_window.mainloop()




def doctor_window():
    main_window.destroy
    ci_si = Tk.Tk()
    ci_si['background'] = "#F8F8F8"
    ci_si.title("Doctor Management")
    ci_si.minsize(width=1000, height=600)
    ci_si.resizable(False, False)

        # Add a title label with background color, border, and font
    title_frame = Frame(ci_si, bg="#393e46", padx=10, pady=10, bd=2, relief="groove")
    title_frame.pack(fill=X)

    l12 = Label(title_frame, text="Doctor Management", bg="#393e46", fg="#eeeeee", font=("Arial", 20, "bold"))
    l12.pack()
    button_bg_color = "#00adb5"
    button_fg_color = "#eeeeee"
    button_font = ("Arial", 12, "bold")
    button_pad_y = 10

    button_frame = Tk.Frame(ci_si, bg="#f2f2f2", padx=20, pady=20, bd=2, relief="groove")
    button_frame.pack(pady=50)

    b8 = Tk.Button(button_frame, text="Add new doctor record", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=add_doctor)
    b8.grid(row=0, column=0, padx=10, pady=10)

    b9 = Tk.Button(button_frame, text="Delete doctor record", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=createNewWindow22)
    b9.grid(row=0, column=1, padx=10, pady=10)

    b10 = Button(button_frame, text="Display doctor records", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=display_doctor)
    b10.grid(row=1, column=0, padx=10, pady=10)

    b11 = Button(button_frame, text="Search the record", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=serch_doc)
    b11.grid(row=1, column=1, padx=10, pady=10)

        

    b5 = Button(ci_si, text="Exit Program", bg="#222831", fg="#eeeeee", font=button_font, pady=button_pad_y, width=15)
    b5.pack(pady=20)

        # Run the main loop
    ci_si.mainloop()

def createdb():
    mydb=sq.connect(host="localhost",user="root",password="1234")
    mycursor=mydb.cursor()
    mycursor.execute("create database if not exists Patient_Record")
    mycursor.execute("use Patient_Record")
    mycursor.execute("create table if not exists Hospital(P_ID int primary key,P_Name varchar(20),age int not null,Disease varchar(20),Incharge varchar(20),Fees int)")


def updaterecord(entry_pid, entry_fees, entry_name, entry_age, entry_disease, entry_incharge):
    mydb = sq.connect(host="localhost", user="root", password="1234")
    mycursor = mydb.cursor()                                                   #setting up the connection to sql in this code
    mycursor.execute("use Patient_Record")
    
    fees = int(entry_fees.get())
    p_id = int(entry_pid.get())
    p_name = entry_name.get()         #.get() is used here for getting the input from the entry we provide
    age = int(entry_age.get())
    disease = entry_disease.get()
    incharge = entry_incharge.get()

    sql = f"UPDATE Hospital SET Fees={fees}, P_Name='{p_name}', age={age}, Disease='{disease}', Incharge='{incharge}' WHERE P_ID={p_id}"
    mycursor.execute(sql)                             # this part uddates the data in sql
    print('Information Updated Successfully')

    messagebox.showinfo("Success", "Information updated successfully")       # open a messagebox to show successfully done       
    mydb.commit()

def search(e13):
    mydb = sq.connect(host="localhost", user="root", password="1234")
    mycursor = mydb.cursor()  
    mycursor.execute("use Patient_Record")

    t = e13.get() 
    mycursor.execute("SELECT * FROM Hospital WHERE P_ID = " + t)

    u = mycursor.fetchone()
    result = f"P_ID: {u[0]}\nP_Name: {u[1]}\nAge: {u[2]}\nDisease: {u[3]}\nIncharge: {u[4]}\nFees: {u[5]}"
    messagebox.showinfo("Result", result) 

    mydb.commit()


def delete_patient_record(entry):

    mydb = sq.connect(
        host="localhost",
        user="root",
        password="1234",
        database="Patient_Record"  # Assuming "Patient_Record" is your database name and setting up connection
    )
    mycursor = mydb.cursor()
    # Get the patientfrom  ID the user
    s = int(entry)
    mycursor.execute("DELETE FROM hospital WHERE P_ID = %s", (s,)) #deleting record 
    # Commit the changes
    mydb.commit()
    # Display success message
    messagebox.showinfo("Success", "Patient record deleted successfully")   
    # Clear the entry field
    entry.delete(0, Tk.END)



def endProgam():
    raise SystemExit
    sys.exit()





def display_with_messagebox():
    mydb = sq.connect(host="localhost", user="root", password="1234")
    mycursor = mydb.cursor()
    mycursor.execute("USE Patient_Record")
    mycursor.execute("SELECT * FROM hospital")
    c = mycursor.fetchall()

    mycursor.close()
    mydb.close()
    
    message = "  HOSPITAL RECORD TABLE  \n\n"
    
    for i in c:
        message += str(i) + "\n"
    
    messagebox.showinfo("Hospital Records", message)

from tkinter import messagebox

from tkinter import messagebox

def createNewWindow2():
    def delete_record():
        patient_id = entry.get()

        if not patient_id:
            messagebox.showerror("Error", "Please enter a patient ID.")
        else:
            delete_patient_record(patient_id)

    new_window = Tk.Tk()
    new_window.title("Delete Records")
    new_window.configure(bg="#EFEFEF")
    new_window.geometry("800x600")

    heading_label = Label(new_window, text="Delete Records", bg="#3498DB", fg="white", bd=10, font=("Arial", 24, "bold"))
    heading_label.pack(pady=20)

    form_frame = Tk.Frame(new_window, bg="#EFEFEF")
    form_frame.pack(pady=50)

    label = Label(form_frame, text="Enter Patient ID", bg="#EFEFEF", fg="#333333", bd=10, font=("Arial", 14))
    label.grid(row=0, column=0, sticky="e", padx=10, pady=10)

    entry = Entry(form_frame, bd=5, font=("Arial", 14))
    entry.grid(row=0, column=1, padx=10, pady=10)

    delete_button = Button(new_window, text="Delete", bg="#7F7FFF", fg="black", font=("Arial", 16, "bold"),
                           relief="flat", activebackground="#5F5FD3",
                           command=delete_record)
    delete_button.place(x=330, y=250, width=140, height=40)

    new_window.mainloop()



def createNewWindow3():
    new_window = Tk.Tk()
    new_window.title("Search Data")
    new_window.configure(bg="#EFEFEF")
    new_window.geometry("800x600")
    
    heading_label = Label(new_window, text="Search Data", bg="#3498DB", fg="white", bd=10, font=("Arial", 24, "bold"))
    heading_label.pack(pady=20)
    
    form_frame = Frame(new_window, bg="#EFEFEF")
    form_frame.pack(pady=100)
    
    search_label = Label(form_frame, text="Enter Patient ID to be searched", bg="#EFEFEF", fg="#333333", bd=10, font=("Arial", 14))
    search_label.grid(row=0, column=0, sticky="e", padx=10, pady=10)
    
    search_entry = Entry(form_frame, bd=5, font=("Arial", 14))
    search_entry.grid(row=0, column=1, padx=10, pady=10)
    
    search_button = Button(new_window, text="Search", bg="#7F7FFF", fg="black", font=("Arial", 16, "bold"), relief="flat",command = lambda : search(search_entry))
    search_button.place(x=45, y=500)
    
    new_window.mainloop()

def createNewWindow4():
    NewWindow3 = Tk.Tk()
    NewWindow3['background'] = "#EFEFEF"  # Light gray background
    NewWindow3.title("Search Data")
    NewWindow3.minsize(width=800, height=600)
    
    button_frame = Frame(NewWindow3, highlightbackground='gray', highlightthickness=1)
    button_frame.pack(pady=20)
    
    update_label = Label(NewWindow3, text="Update Fees", bg="#EFEFEF", bd=10, fg='black', font=("Courier", 15, "bold"))
    update_label.pack()
    
    entry_frame = Frame(NewWindow3, bg="#EFEFEF")
    entry_frame.pack(pady=20)
    
    id_label = Label(entry_frame, text="Patient ID:", fg='black', font=("Courier", 12))
    id_label.grid(row=0, column=0, padx=10, pady=10)
    e16 = Entry(entry_frame, bd=5)
    e16.grid(row=0, column=1, padx=10, pady=10)
    
    fees_label = Label(entry_frame, text="Patient Fees:", fg='black', font=("Courier", 12))
    fees_label.grid(row=1, column=0, padx=10, pady=10)
    e17 = Entry(entry_frame, bd=5)
    e17.grid(row=1, column=1, padx=10, pady=10)
    
    name_label = Label(entry_frame, text="Patient Name:", fg='black', font=("Courier", 12))
    name_label.grid(row=2, column=0, padx=10, pady=10)
    e1 = Entry(entry_frame, bd=5)
    e1.grid(row=2, column=1, padx=10, pady=10)
    
    age_label = Label(entry_frame, text="Patient Age:", fg='black', font=("Courier", 12))
    age_label.grid(row=3, column=0, padx=10, pady=10)
    e6 = Entry(entry_frame, bd=5)
    e6.grid(row=3, column=1, padx=10, pady=10)
    
    disease_label = Label(entry_frame, text="Patient Disease:", fg='black', font=("Courier", 12))
    disease_label.grid(row=4, column=0, padx=10, pady=10)
    e7 = Entry(entry_frame, bd=5)
    e7.grid(row=4, column=1, padx=10, pady=10)
    
    incharge_label = Label(entry_frame, text="Incharge:", fg='black', font=("Courier", 12))
    incharge_label.grid(row=5, column=0, padx=10, pady=10)
    e8 = Entry(entry_frame, bd=5)
    e8.grid(row=5, column=1, padx=10, pady=10)
    
    update_button = Button(NewWindow3, text="Update", bg="#7F7FFF", font=("Courier", 12, "bold"), fg='black', padx=20, pady=10, command=lambda: (updaterecord(e16, e17, e1, e6, e7, e8)))
    update_button.pack(pady=20)
    
    NewWindow3.mainloop()

createdb()

def patient_management():
    main_window.destroy()
    ci_si = Tk.Tk()
    ci_si['background'] = "#F8F8F8"
    ci_si.title("Patient Management")
    ci_si.minsize(width=1000, height=600)
    ci_si.resizable(False, False)

    # Add a title label with background color, border, and font
    title_frame = Tk.Frame(ci_si, bg="#393e46", padx=10, pady=10, bd=2, relief="groove")
    title_frame.pack(fill=X)

    l12 = Tk.Label(title_frame, text="Patient Management", bg="#393e46", fg="#eeeeee", font=("Arial", 20, "bold"))
    l12.pack()

  # Add buttons with custom styles and colors
    button_bg_color = "#00adb5"
    button_fg_color = "#eeeeee"
    button_font = ("Arial", 12, "bold")
    button_pad_y = 10

    button_frame = Tk.Frame(ci_si, bg="#f2f2f2", padx=20, pady=20, bd=2, relief="groove")
    button_frame.pack(pady=50)

    b8 = Tk.Button(button_frame, text="Add new patient", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=add_patient)
    b8.pack(pady=10)

    b9 = Tk.Button(button_frame, text="Delete old record", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=createNewWindow2)
    b9.pack(pady=10)

    b10 = Tk.Button(button_frame, text="Display the record", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=display_with_messagebox)
    b10.pack(pady=10)

    b11 = Tk.Button(button_frame, text="Search the record", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=createNewWindow3)
    b11.pack(pady=10)

    b12 = Tk.Button(button_frame, text="Update a record", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=createNewWindow4)
    b12.pack(pady=10)

    b5 = Tk.Button(ci_si, text="Exit Program", bg="#222831", fg="#eeeeee", font=button_font, pady=button_pad_y, width=15,command=endProgam)
    b5.pack(pady=20)

    # Run the main loop
    ci_si.mainloop()


main_window = Tk.Tk()
main_window['background'] = "#F8F8F8"
main_window.title("Patient Management")
main_window.minsize(width=1000, height=600)
main_window.resizable(False, False)

# Add a title label with background color, border, and font
title_frame = Tk.Frame(main_window, bg="#393e46", padx=10, pady=10, bd=2, relief="groove")
title_frame.pack(fill=X)

l12 = Tk.Label(title_frame, text="Hospital Management", bg="#393e46", fg="#eeeeee", font=("Arial", 20, "bold"))
l12.pack()

# Add buttons with custom styles and colors
button_bg_color = "#00adb5"
button_fg_color = "#eeeeee"
button_font = ("Arial", 12, "bold")
button_pad_y = 10

button_frame = Tk.Frame(main_window, bg="#f2f2f2", padx=20, pady=20, bd=2, relief="groove")
button_frame.pack(pady=50)

b8 = Tk.Button(button_frame, text="Doctor Management", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=doctor_window)
b8.pack(pady=10)

b10 = Tk.Button(button_frame, text="Patient Management", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20,command=patient_management)
b10.pack(pady=10)

b12 = Tk.Button(button_frame, text="Treatments Ongoing", bg=button_bg_color, fg=button_fg_color, font=button_font, pady=button_pad_y, width=20)
b12.pack(pady=10)

b5 = Tk.Button(main_window, text="Exit Program", bg="#222831", fg="#eeeeee", font=button_font, pady=button_pad_y, width=15)
b5.pack(pady=20)

# Run the main loop
main_window.mainloop()
































































































































  