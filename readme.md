# Python Tkinter Calculator

A clean, dark-themed desktop calculator built with Python and Tkinter, designed as a lightweight, modern replacement for the default Windows Calculator.

## Features

- **Dark Modern UI:** Custom dark theme (`#353535`) paired with high-contrast orange accent buttons (`#FF9F0A`).
- **Core & Extended Operations:** Supports addition, subtraction, multiplication, division, parentheses `()`, and squaring ($x^2$).
- **Input Safeguards:** Prevents leading zeros on an empty display, handles backspace (`<-`) cleanly, and safely clears (`C`) or catches invalid operations without crashing.
- **Standalone Windows Executable:** Includes a pre-built `.exe` so you can run the app directly without installing Python.

## Project Structure

```text
calculator/
├── ui.py              # Main Tkinter GUI layout, styling, and window loop
├── functionalitys.py  # Button handlers, expression logic, and input validation
├── test.py            # Testing and entry script
└── calculator.exe     # Standalone Windows executable (optional)
```

## Getting Started

### Option 1: Run the Standalone `.exe` (Windows)
1. Download or clone this repository.
2. Double-click the `.exe` file in the project folder to launch the calculator immediately.
3. *(Optional)* Right-click the `.exe` → **Create shortcut** → **Properties** to assign a custom keyboard shortcut or pin it to your taskbar.

### Option 2: Run from Source
Make sure you have Python 3 installed (Tkinter is included with standard Python installations on Windows).

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
python ui.py
```

## Building the `.exe` Yourself

If you modify the code and want to rebuild the standalone executable with PyInstaller:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed ui.py
```

The compiled executable will be generated inside the `dist/` folder.

## Roadmap

- [ ] Expandable scientific calculator panel ($\sin$, $\cos$, $\tan$, $\sqrt{x}$, $x^y$, $\log$, $\pi$)
- [ ] Full keyboard bindings (`Enter`, `Backspace`, `Escape`, number keys)
- [ ] Light/Dark theme toggle

## License

This project is open-source and available under the [MIT License](LICENSE).