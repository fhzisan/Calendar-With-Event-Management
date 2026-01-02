from tkinter import *
from tkinter import messagebox
from tkcalendar import Calendar
import events

root = Tk()
root.title("Calendar App")
root.geometry("400x450")

cal = Calendar(root, selectmode="day")
cal.pack(pady=10)

Label(root, text = "Event Title").pack()
event_entry = Entry(root, width=30)
event_entry.pack(pady=5)

def add_event():
    date = cal.get_date()
    title = event_entry.get()

    if not title:
        messagebox.showwarning("Error", "Event title required")
        return

    events.add_event(title, date)
    event_entry.delete(0, END)
    messagebox.showinfo("Success", "Event added!")

def show_events():
    date = cal.get_date()
    event_list.delete(0, END)
    for e in events.get_events(date):
        event_list.insert(END, ". " + e)

Button(root, text="Add Event", command=add_event).pack(pady=5)
Button(root, text="Show Events", command=show_events).pack(pady=5)

event_list = Listbox(root, width=40, height=8)
event_list.pack(pady=10)

root.mainloop()

