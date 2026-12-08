import tkinter as tk
from functionalitys import func

fun = func()

class graphical_user_interface:

    def __init__(self):

        # root
        self.root = tk.Tk()
        self.root.configure(bg="#333333")
        #self.root.geometry("302x415")
        self.root.title("Calculator")
        self.root.resizable(False, False)
    

        #panel
        self.panel = tk.Entry(self.root,
                                bg="#353535",
                                fg="#FFFFFF",
                                font=("Segoe UI", 20, "bold"),
                                 width=10)
        self.panel.grid(row=1,
                        column=1,
                        columnspan=4,
                        ipady=20,
                        sticky="nsew")

        # buttons

        self.button0 = tk.Button(self.root,
                                command=lambda: fun.num0(self.panel),
                                text="0",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.button0.grid(row=6, column=2)

        self.button1 = tk.Button(self.root,
                                command=lambda: fun.num1(self.panel),
                                text="1",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.button1.grid(row=5, column=1)

        self.button2 = tk.Button(self.root,
                                command=lambda: fun.num2(self.panel),
                                text="2",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.button2.grid(row=5, column=2)

        self.button3 = tk.Button(self.root,
                                command=lambda: fun.num3(self.panel),
                                text="3",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.button3.grid(row=5, column=3)

        self.button4 = tk.Button(self.root,
                                command=lambda: fun.num4(self.panel),
                                text="4",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.button4.grid(row=4, column=1)

        self.button5 = tk.Button(self.root,
                                command=lambda: fun.num5(self.panel),
                                text="5",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.button5.grid(row=4, column=2)

        self.button6 = tk.Button(self.root,
                                command=lambda: fun.num6(self.panel),
                                text="6",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.button6.grid(row=4, column=3)

        self.button7 = tk.Button(self.root,
                                command=lambda: fun.num7(self.panel),
                                text="7",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.button7.grid(row=3, column=1)

        self.button8 = tk.Button(self.root,
                                command=lambda: fun.num8(self.panel),
                                text="8",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.button8.grid(row=3, column=2)

        self.button9 = tk.Button(self.root,
                                command=lambda: fun.num9(self.panel),
                                text="9",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.button9.grid(row=3, column=3)
        # functionality

        self.equal = tk.Button(self.root,
                                command=lambda: fun.total(self.panel),
                                text="=",
                                height=4,
                                width=9,
                                bg="#FF9F0A",
                                activebackground="#737373",
                                fg="#FFFFFF",
                                relief="flat",)
        self.equal.grid(row=6, column=3)

        self.sum = tk.Button(self.root,
                                command=lambda: fun.summ(self.panel),
                                text="+",
                                height=4,
                                width=9,
                                bg="#FF9F0A",
                                activebackground="#737373",
                                fg="#FFFFFF",
                                relief="flat",)
        self.sum.grid(row=6, column=4)

        self.sub = tk.Button(self.root,
                                command=lambda: fun.subs(self.panel),
                                text="-",
                                height=4,
                                width=9,
                                bg="#FF9F0A",
                                activebackground="#737373",
                                fg="#FFFFFF",
                                relief="flat",)
        self.sub.grid(row=4, column=4)

        self.multi = tk.Button(self.root,
                                command=lambda: fun.multip(self.panel),
                                text="X",
                                height=4,
                                width=9,
                                bg="#FF9F0A",
                                activebackground="#737373",
                                fg="#FFFFFF",
                                relief="flat",)
        self.multi.grid(row=5, column=4)

        self.div = tk.Button(self.root,
                                command=lambda: fun.divi(self.panel),
                                text="/",
                                height=4,
                                width=9,
                                bg="#FF9F0A",
                                activebackground="#737373",
                                fg="#FFFFFF",
                                relief="flat",)
        self.div.grid(row=3, column=4)

        self.back = tk.Button(self.root,
                                command=lambda: fun.backspace(self.panel),
                                text="<-",
                                height=4,
                                width=9,
                                bg="#505050",
                                relief="flat",)
        self.back.grid(row=2, column=2)

        self.clear = tk.Button(self.root,
                                command=lambda: fun.clear(self.panel),
                                text="C",
                                height=4,
                                width=9,
                                bg="#505050",
                                relief="flat",)
        self.clear.grid(row=2, column=1)

        self.arcs = tk.Button(self.root,
                                command=lambda: fun.arcs(self.panel),
                                text="( )",
                                height=4,
                                width=9,
                                bg="#505050",
                                relief="flat",)
        self.arcs.grid(row=2, column=4)
        self.dot = tk.Button(self.root,
                                command=lambda: fun.dots(self.panel),
                                text=",",
                                height=4,
                                width=9,
                                bg="#333333",
                                activebackground="#555555",
                                fg="#FFFFFF",
                                relief="flat",)
        self.dot.grid(row=6, column=1)
        self.square = tk.Button(self.root,
                                command=lambda: fun.squared(self.panel),
                                text="x²",
                                height=4,
                                width=9,
                                bg="#505050",
                                relief="flat",)
        self.square.grid(row=2, column=3)


gui = graphical_user_interface()

gui.root.mainloop()
