import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import pywhatkit as kit

file_path = "C:\\Users\\ADMIN\\Downloads\\WhatsappBulk\\contacts.xlsx"

def upload_file():
    global file_path
    file_path = filedialog.askopenfilename(
        filetypes=[("Excel files", "*.xlsx *.xls")]
    )
    if file_path:
        label_file.config(text=f"Selected File: {file_path.split('/')[-1]}")

def send_bulk_messages():
    global file_path
    full_text = text_message.get("1.0", tk.END).strip()

    if not file_path:
        messagebox.showwarning("Warning", "Please upload an Excel file")
        return

    if "{name}" not in full_text:
        messagebox.showwarning(
            "Warning",
            "Message must contain {name} at least once"
        )
        return

    # Split messages by separator
    messages = [m.strip() for m in full_text.split("---") if m.strip()]

    try:
        df = pd.read_excel(file_path)

        if "Name" not in df.columns or "Number" not in df.columns:
            messagebox.showerror(
                "Error",
                "Excel must contain columns: Name and Number"
            )
            return

        for index, row in df.iterrows():
            name = str(row["Name"]).strip()
            number = str(row["Number"]).strip()

            for msg in messages:
                personalized_msg = msg.replace("{name}", name)

                try:
                    kit.sendwhatmsg_instantly(number, personalized_msg, 10, True)
                except Exception as e:
                    print(f"Failed for {number}: {e}")

        messagebox.showinfo("Success", "All Bulk WhatsApp Messages Sent!")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to read file: {e}")

# ---------- GUI ----------
root = tk.Tk()
root.title("WhatsApp Bulk Messenger (Excel + Multiple Messages)")
root.geometry("550x500")

tk.Label(root, text="Step 1: Upload Excel File").pack(pady=5)

btn_upload = tk.Button(root, text="Upload Excel", command=upload_file)
btn_upload.pack()

label_file = tk.Label(root, text="No file selected")
label_file.pack()

tk.Label(root, text="\nStep 2: Enter Messages (use {name})").pack()
tk.Label(root, text="Use --- to separate messages").pack()

text_message = tk.Text(root, height=10, width=60)
text_message.pack()

text_message.insert(
    tk.END,
"""Hi {name},
This is message 1.
---
Hello {name},
This is message 2.
---
Dear {name},
This is message 3.
"""
)

btn_send = tk.Button(root, text="Send Bulk WhatsApp", command=send_bulk_messages)
btn_send.pack(pady=15)

root.mainloop()
