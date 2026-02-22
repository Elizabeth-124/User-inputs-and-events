import customtkinter as ctk
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app=ctk.CTk()
app.geometry("400x400")
app.title("Greetings")

def greet():
    user_input=entry.get()
    result_label.configure(text=f"Hello {user_input}")
 

entry=ctk.CTkEntry(app,placeholder_text="Enter your name")
entry.pack(pady=10)


button=ctk.CTkButton(app,text="Greet",command=greet)
button.pack(pady=10)

result_label=ctk.CTkLabel(app,text="waiting",font=("Roboto",24))
result_label.pack(pady=10)

app.mainloop()