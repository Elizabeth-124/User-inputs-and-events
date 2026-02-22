import customtkinter as ctk
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app=ctk.CTk()
app.geometry("400x400")
app.title("Calculator")

first_entry=ctk.CTkEntry(app,placeholder_text="Enter the first number: ")
first_entry.pack(pady=10)
second_entry=ctk.CTkEntry(app,placeholder_text="Enter the second number: ")
second_entry.pack(pady=10)

def add():
    try:
        num1=first_entry.get()
        num2=second_entry.get()
        num1=float(num1)
        num2=float(num2)
        sum=num1+num2
        print(sum)

    except ValueError as e:
        result_label.configure(text="Invalid Input")

btn_add=ctk.CTkButton(app, text="add", command=add)
btn_add.pack(pady=10)

app.mainloop()
