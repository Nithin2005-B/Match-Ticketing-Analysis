import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from sklearn.linear_model import LinearRegression
import numpy as np
import tkinter as tk
from tkinter import ttk, messagebox

# Initialize database
def init_db():
    conn = sqlite3.connect("ticketing.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS tickets (
                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                      event_id INTEGER,
                      sale_date TEXT,
                      price REAL)''')
    conn.commit()
    conn.close()

# Function to add a new ticket
def add_ticket():
    try:
        event_id = int(event_id_entry.get())
        price = float(price_entry.get())
        sale_date = datetime.now().strftime("%Y-%m-%d")

        conn = sqlite3.connect("ticketing.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tickets (event_id, sale_date, price) VALUES (?, ?, ?)",
                       (event_id, sale_date, price))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Ticket added successfully!")
        view_tickets()
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for Event ID and Price.")

# Function to view tickets
def view_tickets():
    conn = sqlite3.connect("ticketing.db")
    df = pd.read_sql_query("SELECT * FROM tickets", conn)
    conn.close()

    tree.delete(*tree.get_children())
    for _, row in df.iterrows():
        tree.insert("", "end", values=(row["id"], row["event_id"], row["sale_date"], row["price"]))

# Function to delete a selected ticket
def delete_ticket():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("Error", "Please select a ticket to delete.")
        return

    ticket_id = tree.item(selected_item, "values")[0]

    conn = sqlite3.connect("ticketing.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tickets WHERE id = ?", (ticket_id,))
    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Ticket deleted successfully!")
    view_tickets()

# Function to update a selected ticket
def update_ticket():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("Error", "Please select a ticket to update.")
        return

    try:
        ticket_id = tree.item(selected_item, "values")[0]
        new_price = float(price_entry.get())

        conn = sqlite3.connect("ticketing.db")
        cursor = conn.cursor()
        cursor.execute("UPDATE tickets SET price = ? WHERE id = ?", (new_price, ticket_id))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Ticket updated successfully!")
        view_tickets()
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid price.")

# Initialize GUI
root = tk.Tk()
root.title("Match Ticketing Analysis Tool")
root.geometry("1000x2000")
root.configure(bg="skyblue")

title_label = tk.Label(root, text="Match Ticketing Analysis Tool", font=("Arial", 24, "bold"), fg="black", bg="green")
title_label.pack(fill=tk.X, pady=5)

tk.Label(root, text="Event ID:", font=("Arial", 18), fg='red',bg="black").pack()
event_id_entry = tk.Entry(root)
event_id_entry.pack(pady=2)

tk.Label(root, text="Price:", font=("Arial", 18),fg='red', bg="black").pack()
price_entry = tk.Entry(root)
price_entry.pack(pady=2)

# Buttons for operations
btn_frame = tk.Frame(root, bg="white")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Ticket", command=add_ticket, bg="green", fg="white", font=("Arial", 20), width=15).grid(row=1, column=0, padx=5, pady=2)
tk.Button(btn_frame, text="Update Ticket", command=update_ticket, bg="yellow", fg="black", font=("Arial", 20), width=15).grid(row=1, column=1, padx=5, pady=2)
tk.Button(btn_frame, text="Delete Ticket", command=delete_ticket, bg="red", fg="yellow", font=("Arial", 20), width=15).grid(row=1, column=3, padx=5, pady=2)

# Table to display tickets
tree_frame = tk.Frame(root)
tree_frame.pack(pady=10, fill="both", expand=True)

columns = ("ID", "Event ID", "Sale Date", "Price")
tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=120)

tree.pack(fill="both", expand=True)

# Initialize database and load tickets
init_db()
view_tickets()

root.mainloop()
