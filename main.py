import tkinter as tk


window = tk.Tk()

window.title(string="Calculadora")


text = ""
def change_text(num):
    global text
    text += num["text"]
    if text == "+" or text == "x" or text == "-" or text == "÷":
        text = ""

    number_label.config(text=text)

def clear_number():
    global text
    text = text[:-1]
    number_label.config(text=text)


def equal():
    global text
    if "x" in text:
        numbers = text.split("x")
        total = float(numbers[0]) * float(numbers[1])
        number_label.config(text=total)
    elif "+" in text:
        numbers = text.split("+")
        total = float(numbers[0]) + float(numbers[1])
        number_label.config(text=total)
    elif "-" in text:
        numbers = text.split("-")
        total = float(numbers[0]) - float(numbers[1])
        number_label.config(text=total)
    elif "÷" in text:
        numbers = text.split("÷")
        total = float(numbers[0]) / float(numbers[1])
        number_label.config(text=total)

    text = ""


number_label = tk.Label(window, text="",borderwidth=2, relief="groove")
number_label.grid(column=0, row=0, columnspan=4, sticky="we")

dot_button =  tk.Button(window, text=".", command=lambda: change_text(dot_button))
dot_button.grid(column=2, row=5, sticky="we")


num_0 = tk.Button(window, text="0", command=lambda: change_text(num_0))
num_0.grid(column=0, row=5, columnspan=2, sticky="we")

num_1 = tk.Button(window, text="1", command=lambda: change_text(num_1))
num_1.grid(column=0, row=4)

num_2 = tk.Button(window, text="2", command=lambda: change_text(num_2))
num_2.grid(column=1, row=4)

num_3 = tk.Button(window, text="3", command=lambda: change_text(num_3))
num_3.grid(column=2, row=4)

num_4 = tk.Button(window, text="4", command=lambda: change_text(num_4))
num_4.grid(column=0, row=3)

num_5 = tk.Button(window, text="5", command=lambda: change_text(num_5))
num_5.grid(column=1, row=3)

num_6 = tk.Button(window, text="6", command=lambda: change_text(num_6))
num_6.grid(column=2, row=3)

num_7 = tk.Button(window, text="7", command=lambda: change_text(num_7))
num_7.grid(column=0, row=2)

num_8 = tk.Button(window, text="8", command=lambda: change_text(num_8))
num_8.grid(column=1, row=2)

num_9 = tk.Button(window, text="9", command=lambda: change_text(num_9))
num_9.grid(column=2, row=2)

sum_button = tk.Button(window, text="+", command=lambda: change_text(sum_button))
sum_button.grid(column=3, row=4, sticky="we")

sub_button = tk.Button(window, text="-", command=lambda: change_text(sub_button))
sub_button.grid(column=3, row=3, sticky="we")

multi_button = tk.Button(window, text="x", command=lambda: change_text(multi_button))
multi_button.grid(column=3, row=2, sticky="we")

div_button = tk.Button(window, text="÷", command=lambda: change_text(div_button))
div_button.grid(column=3, row=1)

clear_button = tk.Button(window, text="c", command=clear_number)
clear_button.grid(column=0, row=1, columnspan=3, sticky="we")

equal_button =  tk.Button(window, text="=", command=equal)
equal_button.grid(column=3, row=5, sticky="we")




window.mainloop()