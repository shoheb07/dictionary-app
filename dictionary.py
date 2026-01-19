import tkinter as tk
from PyDictionary import PyDictionary

dictionary = PyDictionary()

def search_word():
    word = entry.get()
    text.delete(1.0, tk.END)

    meaning = dictionary.meaning(word)
    synonyms = dictionary.synonym(word)
    antonyms = dictionary.antonym(word)

    if meaning:
        text.insert(tk.END, f"Word: {word}\n\n")
        for part, defs in meaning.items():
            text.insert(tk.END, f"{part}:\n")
            for d in defs:
                text.insert(tk.END, f"- {d}\n")
            text.insert(tk.END, "\n")
    else:
        text.insert(tk.END, "Meaning not found.\n")

    if synonyms:
        text.insert(tk.END, f"Synonyms: {', '.join(synonyms[:5])}\n")

    if antonyms:
        text.insert(tk.END, f"Antonyms: {', '.join(antonyms[:5])}\n")

# UI
root = tk.Tk()
root.title("Dictionary App")
root.geometry("500x500")

tk.Label(root, text="Enter Word", font=("Arial", 14)).pack(pady=5)
entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=5)

tk.Button(root, text="Search", font=("Arial", 12), command=search_word).pack(pady=10)

text = tk.Text(root, wrap=tk.WORD, font=("Arial", 12))
text.pack(expand=True, fill="both", padx=10, pady=10)

root.mainloop()
