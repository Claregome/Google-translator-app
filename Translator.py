from tkinter import *
from tkinter import ttk, messagebox

import pyttsx3
from deep_translator import GoogleTranslator

root = Tk()
root.title("Language Translator")
root.geometry("1080x400")
root.resizable(False, False)
root.configure(background="white")

# Language options
languages = [
    "english", "french", "german", "spanish", "swahili", "zulu", "afrikaans", "chinese", "japanese", "korean",
    "russian",
    "portuguese", "italian", "arabic", "turkish", "hindi"
]


def label_change():
    label1.configure(text=combo1.get().upper())
    label2.configure(text=combo2.get().upper())
    root.after(1000, label_change)


def translate_now():
    text_ = text1.get(1.0, END).strip()
    dest_lang = combo2.get().lower()

    try:
        translated = GoogleTranslator(source='auto', target=dest_lang).translate(text_)
        text2.delete(1.0, END)
        text2.insert(END, translated)
    except Exception as e:
        messagebox.showerror("Translation Error", f"An error occurred:\n{e}")


# icon
try:
    image_icon = PhotoImage(file="google.png")
    root.iconphoto(False, image_icon)
except:
    pass  # skip if image not found

# arrow image
try:
    arrow_image = PhotoImage(file="arrows.png")
    image_label = Label(root, image=arrow_image, width=150)
    image_label.place(x=460, y=50)
except:
    pass  # skip if image not found

# first combo box
combo1 = ttk.Combobox(root, values=languages, font="Roboto 14", state="readonly")
combo1.place(x=110, y=20)
combo1.set("english")
combo1.set("Auto Detect")

label1 = Label(root, text="ENGLISH", font="segoe 30 bold", bg="white", width=18, bd=5, relief=GROOVE)
label1.place(x=10, y=50)

# second combo box
combo2 = ttk.Combobox(root, values=languages, font="Roboto 14", state="readonly")
combo2.place(x=730, y=20)
combo2.set("french")

label2 = Label(root, text="FRENCH", font="segoe 30 bold", bg="white", width=18, bd=5, relief=GROOVE)
label2.place(x=620, y=50)

# first frame
f = Frame(root, bg="black", bd=5)
f.place(x=10, y=118, width=440, height=210)

text1 = Text(f, font="Roboto 20", bg="white", relief=GROOVE, wrap=WORD)
text1.place(x=0, y=0, width=430, height=200)

scrollbar1 = Scrollbar(f)
scrollbar1.pack(side="right", fill='y')
scrollbar1.configure(command=text1.yview)
text1.configure(yscrollcommand=scrollbar1.set)

# second frame
f1 = Frame(root, bg="black", bd=5)
f1.place(x=620, y=118, width=440, height=210)

text2 = Text(f1, font="Roboto 20", bg="white", relief=GROOVE, wrap=WORD)
text2.place(x=0, y=0, width=430, height=200)

scrollbar2 = Scrollbar(f1)
scrollbar2.pack(side="right", fill='y')
scrollbar2.configure(command=text2.yview)
text2.configure(yscrollcommand=scrollbar2.set)

# translate button
translate = Button(root, text="Translate", font=("Roboto", 15), activebackground="white", cursor="hand2",
                   bd=1, width=10, height=2, bg="black", fg="white", command=translate_now)
translate.place(x=476, y=250)


def speak_text():
    engine = pyttsx3.init()
    engine.say(text2.get(1.0, END))
    engine.runAndWait()


speak_button = Button(root, text="🔊 Speak", font=("Roboto", 13), bg="gray", fg="white",
                      command=speak_text)
speak_button.place(x=480, y=320)

label_change()

root.mainloop()
