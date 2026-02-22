import customtkinter as ctk
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app=ctk.CTk()
app.geometry("400x400")
app.title("Greetings")

def greet():
    print(f"Hello {entry.get()}")

entry=ctk.CTkEntry(app,placeholder_text="Enter your name")
entry.pack(pady=10)


button=ctk.CTkButton(app,text="Greet",command=greet)
button.pack(pady=10)

app.mainloop()