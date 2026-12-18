# Python GUI Calculator

## Project Overview

**Python GUI Calculator** is a desktop calculator application built with Python and its standard `tkinter` GUI toolkit. It features a clean dark-themed interface, a responsive 5×4 button grid, real-time expression formatting, dynamic live result previews, physical keyboard support, and safe error handling—all implemented with zero external dependencies.

---

## Project Objectives

- Build an intuitive, beginner-friendly desktop GUI application using Python's built-in `tkinter` module.
- Separate core arithmetic operations (`add`, `subtract`, `multiply`, `divide`) from GUI layout and button/keyboard event handling.
- Implement accurate arithmetic expression parsing with standard operator precedence (`*` and `/` before `+` and `-`), unary negative numbers, and decimal validation.
- Handle edge cases such as division by zero, incomplete expressions, and numeric overflow without crashing the application.
- Package a clean, well-documented, dependency-free project ready for internship submission.

---

## Technologies Used

- **Python 3** — Core programming language.
- **Tkinter (`tkinter`)** — Python's built-in standard library GUI framework (no third-party packages required).

---

## Key Features

- **Modern Dark Interface**: High-contrast two-line display and color-coded buttons for numbers, operators, `C`, `DEL`, and `=`.
- **Full Basic Arithmetic**: Number buttons `0`–`9`, decimal point (`.`), Addition (`+`), Subtraction (`-`), Multiplication (`*`), and Division (`/`).
- **Dynamic Two-Line Display**:
  - Top line displays the formatted expression (e.g., `12 + 8` and `12 + 8 =` upon evaluation).
  - Bottom line displays the live calculated result as you type and automatically scales font size for longer values.
- **Expression Controls**:
  - `C` clears the current expression and resets the display to `0`.
  - `DEL` deletes the last entered character (or clears an active error state).
- **Smart Input Validation**:
  - Prevents duplicate decimal points within the same number segment.
  - Prevents stacking invalid binary operators while still allowing negative operands (e.g., `5 * -2`).
  - Supports scientific notation chaining for very large or very small results.
- **Keyboard Shortcuts**:
  - `0`–`9`, `.`, `+`, `-`, `*`, `/` for numeric and operator input
  - `Enter` or `=` to calculate the result
  - `Backspace` for `DEL`
  - `Esc` or `c` for `C`
- **Exception Safety**: Catches `ZeroDivisionError`, `ValueError`, `OverflowError`, and unexpected exceptions cleanly, displaying clear messages and recovering on the next input.

---

## Task Workflow

1. **Step 1 — Planning & Project Setup**  
   Defined the functional requirements (0–9 digits, `+`, `-`, `*`, `/`, `.`, `C`, `DEL`, `=`, dynamic display, and error handling) and created the single-file entry point `main.py` using only built-in `tkinter`.

2. **Step 2 — Arithmetic Engine & Expression Parser**  
   Implemented standalone arithmetic functions (`add`, `subtract`, `multiply`, `divide`), a tokenizer (`tokenize_expression`) supporting decimals, unary minus, and scientific notation, a two-pass precedence evaluator (`evaluate_expression`), and display formatters (`format_number`, `format_expression_for_display`).

3. **Step 3 — Tkinter GUI Layout**  
   Designed `CalculatorApp` with a modern dark palette (`#1E1E2E` background, `#181825` display), a two-line expression/result header, and a responsive 5×4 `grid` layout where `C` and `0` span two columns.

4. **Step 4 — Event Handling & Exception Management**  
   Built dedicated handlers (`on_number_click`, `on_operator_click`, `on_decimal_click`, `on_clear_click`, `on_delete_click`, `on_equal_click`, `on_key_press`) wired to both GUI buttons and keyboard events, wrapped with `try`/`except` error handling and automatic state recovery.

5. **Step 5 — Testing, Documentation & Submission Packaging**  
   Verified arithmetic accuracy, widget callbacks, error recovery, and application startup; organized the submission directory with `README.md`, `screenshots/`, and `.gitignore`; and packaged the verified files into a ZIP archive.

---

## How the Calculator Works

1. **Input Collection**: Clicking a button or pressing a key triggers its dedicated handler method in `CalculatorApp` (`on_number_click`, `on_operator_click`, `on_decimal_click`, `on_clear_click`, `on_delete_click`, or `on_equal_click`).
2. **Live Display Update**: `_update_display()` formats `self.expression` with readable spacing via `format_expression_for_display()` and attempts a live calculation using `evaluate_expression()`.
3. **Tokenization & Precedence Evaluation**:
   - `tokenize_expression()` converts the raw string into alternating `float` operands and operator strings (`+`, `-`, `*`, `/`), handling unary `-` and scientific notation.
   - `evaluate_expression()` performs a first left-to-right pass for `*` and `/` (calling `multiply` and `divide`), followed by a second left-to-right pass for `+` and `-` (calling `add` and `subtract`).
4. **Result Formatting & Error Handling**:
   - `format_number()` removes minor floating-point noise (e.g., `0.1 + 0.2` → `0.3`) and strips unnecessary trailing `.0` decimals.
   - `_set_result_text()` adjusts the font size (28pt, 22pt, or 17pt) and text color (`#CDD6F4` normal, `#F38BA8` error) so results and messages always fit cleanly.

---

## How to Install and Run

### Prerequisites

- **Python 3.x** (Tkinter is bundled with standard Python installations on Windows).
- No external libraries or `pip install` steps are required.

### Running the Application

1. Open a terminal (PowerShell or Command Prompt) inside the `Python_GUI_Calculator_Submission` directory.
2. Start the calculator:

```powershell
python main.py
```

*(On Windows, if `python` is not mapped in `PATH`, you can run `py main.py`.)*

---

## Testing and Expected Results

| Test Case | Input / Action | Expected Result |
| :--- | :--- | :--- |
| **Basic Addition** | `12 + 8 =` | Top shows `12 + 8 =`, bottom shows `20` (live preview shows `20` before pressing `=`) |
| **Operator Precedence** | `10 - 3 * 2 =` | Evaluates multiplication first and displays `4` |
| **Floating-Point Precision** | `0.1 + 0.2 =` | Displays `0.3` cleanly without floating-point artifacts |
| **Negative Operands** | `-5 + 3 =` / `5 * -2 =` | Displays `-2` and `-10` respectively |
| **Decimal Guard** | `0 . 5 . 2` | Blocks the second `.` and keeps `0.52` |
| **Delete (`DEL`)** | `0.52` → `DEL` | Removes last character, leaving `0.5` |
| **Clear (`C`)** | Press `C` | Resets expression to empty and display to `0` |
| **Division by Zero** | `9 / 0 =` | Displays `Cannot divide by 0` in error color without crashing; next input recovers cleanly |
| **Invalid / Incomplete Input** | `7 + =` | Displays `Invalid Input` without crashing; pressing `C` or a new digit recovers cleanly |

---

## Project Structure

```text
Python_GUI_Calculator_Submission/
├── main.py          # Complete Tkinter calculator source code
├── README.md        # Project documentation
├── screenshots/     # Folder reserved for application screenshots (add manually)
└── .gitignore       # Git ignore rules for cache, virtual environments, and temp files
```

---

## Skills Learned

- Designing desktop GUIs with Python's `tkinter` (`Frame`, `Label`, `Button`, `StringVar`, and responsive `grid` geometry management).
- Structuring clean, modular code by separating pure arithmetic logic from UI state and event handlers.
- Writing a custom tokenizer and two-pass arithmetic expression evaluator with operator precedence.
- Implementing defensive input validation and structured exception handling (`ZeroDivisionError`, `ValueError`, `OverflowError`).
- Binding physical keyboard events alongside mouse button callbacks for a responsive user experience.
- Packaging and documenting a Python project cleanly for submission.
