import tkinter as tk
from tkinter import messagebox




class func:

    def __init__(self):

        self.arc = False

    def num0(self, panel):

        current = panel.get()

        if not current:
            return
        panel.insert(tk.END, "0")
        
    def num1(self, panel):
        panel.insert(tk.END, "1")
        
    def num2(self, panel):
        panel.insert(tk.END, "2")

    def num3(self, panel):
        panel.insert(tk.END, "3")

    def num4(self, panel):
        panel.insert(tk.END, "4")

    def num5(self, panel):
        panel.insert(tk.END, "5")

    def num6(self, panel):
        panel.insert(tk.END, "6")

    def num7(self, panel):
        panel.insert(tk.END, "7")

    def num8(self, panel):
        panel.insert(tk.END, "8")

    def num9(self, panel):
        panel.insert(tk.END, "9")

    #functionality

    def squared(self, panel):

        current = panel.get()
        if not current: 
            return
        else:
            panel.insert(tk.END, "**2")

    def dots(self, panel):
        
        current = panel.get()
        if not current: 
            return
        else:
            panel.insert(tk.END, ",")

    def arcs(self, panel):

        if not self.arc:
            self.arc = True
            panel.insert(tk.END, "(")
        else:
            self.arc = False
            panel.insert(tk.END, ")")
        

    def summ(self, panel):

        current = panel.get()
        if not current:
            return
        if panel:
            panel.insert(tk.END, "+")

    def subs(self, panel):

        current = panel.get()
        if not current:
            return
        if panel:
            panel.insert(tk.END, "-")

    def multip(self, panel):

        current = panel.get()
        if not current:
            return
        if panel:
            panel.insert(tk.END, "*")

    def divi(self, panel):

        current = panel.get()
        if not current:
            return
        if panel:
            panel.insert(tk.END, "/")

    def backspace(self, panel):
        current = panel.get()

        current = current[:-1]

        panel.delete(0, tk.END)

        panel.insert(tk.END, current)

    def clear(self, panel):
        panel.delete(0, tk.END)

    def total(self, panel):

        ope = panel.get()

        try:

            result = eval(ope)
            panel.delete(0, tk.END)

            panel.insert(tk.END, str(result))

        except RuntimeError:

            messagebox.showerror(message="Please Try Again!")
            panel.delete(0, tk.END)

        except ZeroDivisionError:

            messagebox.showerror("Math Error", "Cannot divide by zero!")
            panel.delete(0, tk.END)

        except SyntaxError:

            messagebox.showerror("Syntax Error", "Incomplete or invalid math format.")
            panel.delete(0, tk.END)

        except TypeError:

            messagebox.showerror("Syntax Error", "Use '*' for multiplication (e.g., 5*(2)).")
            panel.delete(0, tk.END)

        except OverflowError:

            messagebox.showerror("Math Error", "Number is too large!")
            panel.delete(0, tk.END)
            
        except Exception:

            messagebox.showerror("Error", "Invalid input.")
            panel.delete(0, tk.END)
             
