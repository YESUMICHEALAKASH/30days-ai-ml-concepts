import tkinter as tk
from deep_translator import GoogleTranslator

# Function to translate text
def translate_text():
    english_text = input_text.get("1.0", tk.END).strip()
    
    if english_text == "":
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, "Please enter English text")
        return
    
    tamil_text = GoogleTranslator(source='en', target='ta').translate(english_text)
    
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, tamil_text)

# Create main window
root = tk.Tk()
root.title("English to Tamil Translator")
root.geometry("500x400")

# Label
tk.Label(root, text="Enter English Text", font=("Arial", 12)).pack(pady=5)

# Input Text Box
input_text = tk.Text(root, height=6, width=50)
input_text.pack(pady=5)

# Translate Button
tk.Button(root, text="Translate to Tamil", command=translate_text,
          font=("Arial", 12), bg="green", fg="white").pack(pady=10)

# Output Label
tk.Label(root, text="Tamil Translation", font=("Arial", 12)).pack(pady=5)

# Output Text Box
output_text = tk.Text(root, height=6, width=50)
output_text.pack(pady=5)

# Run the UI
root.mainloop()