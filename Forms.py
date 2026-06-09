import tkinter as tk
def create_forms(fields,title):
     
     #-----------WINDOWS----------
     root=tk.Tk()
     root.title(title)
     root.geometry("400x500")
     
     #----------DICTIONARY---------
     entries={}

     #-------FIELD LOOPING--------
     for field in fields:
          label=tk.Label(root,text=field)
          label.pack(pady=5)

          entry=tk.Entry(root)
          entry.pack(pady=5)

          entries[field]=entry
     
     def submit():
         data={}
         for field in entries:
              data[field]=entries[field].get()
         print(data)
     submit_btn=tk.Button(root,text="SUBMIT",command=submit)
     submit_btn.pack(pady=5)
     root.mainloop()
create_forms(["Name","Class","Roll_no","Section"],"ID Form")
