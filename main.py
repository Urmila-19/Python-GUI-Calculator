"""
Python GUI Calculator
---------------------
A beginner-friendly desktop calculator built using Python's built-in Tkinter module.
Supports basic arithmetic (+, -, *, /), decimals, dynamic expression/result display,
keyboard input, Clear (C), Delete (DEL), and safe error handling.
"""

import tkinter as tk


# ==============================================================================
# 1. Arithmetic Operation Functions
# ==============================================================================


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers (a - b)."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers (a / b).

    Raises:
        ZeroDivisionError: If the divisor b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


# ==============================================================================
# 2. Expression Parsing, Evaluation, and Formatting Helpers
# ==============================================================================

OPERATORS = ("+", "-", "*", "/")


def format_number(value: float) -> str:
    """Format a numeric result cleanly for the calculator display."""
    if value == float("inf") or value == float("-inf") or value != value:
        raise OverflowError("Result is out of range.")

    # Reduce minor floating-point representation noise (e.g., 0.1 + 0.2).
    rounded = round(value, 10)
    if rounded == 0:
        return "0"

    if abs(rounded) >= 1e12 or abs(rounded) < 1e-9:
        return f"{rounded:.6g}"

    if rounded == int(rounded):
        return str(int(rounded))

    # Strip unnecessary trailing zeros after the decimal point.
    text = f"{rounded:.10f}".rstrip("0").rstrip(".")
    return text


def format_expression_for_display(expression: str) -> str:
    """Insert readable spaces around binary operators without altering unary minus."""
    if not expression:
        return ""

    parts = []
    for index, char in enumerate(expression):
        if char in OPERATORS:
            # Keep unary minus or scientific-notation signs attached to their number.
            is_unary_minus = char == "-" and (
                index == 0 or expression[index - 1] in OPERATORS
            )
            is_exponent_sign = index > 0 and expression[index - 1] in ("e", "E")
            if is_unary_minus or is_exponent_sign:
                parts.append(char)
            else:
                parts.append(f" {char} ")
        else:
            parts.append(char)
    return "".join(parts)


def tokenize_expression(expression: str) -> list:
    """Convert an expression string into a list of floats and operator strings."""
    cleaned = expression.replace(" ", "")
    if not cleaned:
        raise ValueError("Empty expression.")

    tokens = []
    index = 0
    length = len(cleaned)

    while index < length:
        char = cleaned[index]

        # Check if '-' is a unary sign at the start or right after another operator.
        is_unary_minus = (
            char == "-"
            and (index == 0 or (tokens and isinstance(tokens[-1], str)))
        )

        if char.isdigit() or char == "." or is_unary_minus:
            num_start = index
            if is_unary_minus:
                index += 1

            dot_count = 0
            digit_count = 0
            while index < length and (cleaned[index].isdigit() or cleaned[index] == "."):
                if cleaned[index] == ".":
                    dot_count += 1
                    if dot_count > 1:
                        raise ValueError("Invalid decimal number.")
                else:
                    digit_count += 1
                index += 1

            if digit_count == 0:
                raise ValueError("Incomplete number in expression.")

            # Support scientific notation (e.g., 1e+12 or 1e-10).
            if index < length and cleaned[index] in ("e", "E"):
                index += 1
                if index < length and cleaned[index] in ("+", "-"):
                    index += 1
                exp_digits = 0
                while index < length and cleaned[index].isdigit():
                    exp_digits += 1
                    index += 1
                if exp_digits == 0:
                    raise ValueError("Invalid scientific notation.")

            num_str = cleaned[num_start:index]
            tokens.append(float(num_str))
        elif char in OPERATORS:
            # Two binary operators in a row (e.g., "5+*2") is invalid.
            if not tokens or isinstance(tokens[-1], str):
                raise ValueError("Misplaced operator.")
            tokens.append(char)
            index += 1
        else:
            raise ValueError(f"Invalid character: {char}")

    if isinstance(tokens[-1], str):
        raise ValueError("Expression cannot end with an operator.")

    return tokens


def evaluate_expression(expression: str) -> float:
    """Evaluate an arithmetic expression respecting standard operator precedence.

    Multiplication (*) and division (/) are evaluated before addition (+) and
    subtraction (-). Uses the dedicated arithmetic functions defined above.
    """
    tokens = tokenize_expression(expression)

    # First pass: evaluate * and / from left to right.
    reduced_tokens = [tokens[0]]
    index = 1
    while index < len(tokens):
        operator = tokens[index]
        right_operand = tokens[index + 1]

        if operator == "*":
            reduced_tokens[-1] = multiply(reduced_tokens[-1], right_operand)
        elif operator == "/":
            reduced_tokens[-1] = divide(reduced_tokens[-1], right_operand)
        else:
            reduced_tokens.append(operator)
            reduced_tokens.append(right_operand)

        index += 2

    # Second pass: evaluate + and - from left to right.
    result = reduced_tokens[0]
    index = 1
    while index < len(reduced_tokens):
        operator = reduced_tokens[index]
        right_operand = reduced_tokens[index + 1]

        if operator == "+":
            result = add(result, right_operand)
        elif operator == "-":
            result = subtract(result, right_operand)

        index += 2

    return result


# ==============================================================================
# 3. Tkinter Calculator Application
# ==============================================================================


class CalculatorApp:
    """Main Tkinter GUI application for the Python GUI Calculator."""

    # Modern dark theme color palette
    BG_COLOR = "#1E1E2E"
    DISPLAY_BG = "#181825"
    EXPRESSION_FG = "#A6ADC8"
    RESULT_FG = "#CDD6F4"
    ERROR_FG = "#F38BA8"

    BTN_NUM_BG = "#313244"
    BTN_NUM_ACTIVE = "#45475A"
    BTN_OP_BG = "#45475A"
    BTN_OP_FG = "#89B4FA"
    BTN_OP_ACTIVE = "#585B70"
    BTN_CLEAR_BG = "#F38BA8"
    BTN_CLEAR_FG = "#11111B"
    BTN_CLEAR_ACTIVE = "#EBA0AC"
    BTN_DEL_BG = "#FAB387"
    BTN_DEL_FG = "#11111B"
    BTN_DEL_ACTIVE = "#F9E2AF"
    BTN_EQ_BG = "#A6E3A1"
    BTN_EQ_FG = "#11111B"
    BTN_EQ_ACTIVE = "#94E2D5"

    def __init__(self, root: tk.Tk) -> None:
        """Initialize the main window, state variables, display, and buttons."""
        self.root = root
        self.root.title("Python GUI Calculator")
        self.root.geometry("360x520")
        self.root.minsize(320, 460)
        self.root.configure(bg=self.BG_COLOR)

        # Calculator internal state
        self.expression = ""
        self.just_evaluated = False
        self.has_error = False

        # Tkinter variables bound to the display labels
        self.expression_var = tk.StringVar(value="")
        self.result_var = tk.StringVar(value="0")

        self._create_display()
        self._create_buttons()
        self._bind_keyboard()

    # --------------------------------------------------------------------------
    # UI Construction
    # --------------------------------------------------------------------------

    def _create_display(self) -> None:
        """Create the two-line display area for the expression and dynamic result."""
        display_frame = tk.Frame(
            self.root,
            bg=self.DISPLAY_BG,
            padx=18,
            pady=18,
        )
        display_frame.pack(fill="x", padx=14, pady=(14, 10))

        # Top line: entered expression
        self.expression_label = tk.Label(
            display_frame,
            textvariable=self.expression_var,
            anchor="e",
            bg=self.DISPLAY_BG,
            fg=self.EXPRESSION_FG,
            font=("Segoe UI", 14),
        )
        self.expression_label.pack(fill="x")

        # Bottom line: current input / live result / error message
        self.result_label = tk.Label(
            display_frame,
            textvariable=self.result_var,
            anchor="e",
            bg=self.DISPLAY_BG,
            fg=self.RESULT_FG,
            font=("Segoe UI", 28, "bold"),
        )
        self.result_label.pack(fill="x", pady=(6, 0))

    def _create_buttons(self) -> None:
        """Create and arrange calculator buttons in a responsive 5x4 grid."""
        button_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        button_frame.pack(fill="both", expand=True, padx=14, pady=(0, 14))

        # Configure grid weights so buttons resize evenly with the window
        for row in range(5):
            button_frame.grid_rowconfigure(row, weight=1)
        for col in range(4):
            button_frame.grid_columnconfigure(col, weight=1)

        # Button layout definition:
        # (text, row, column, columnspan, style_type, command_callback)
        buttons = [
            ("C", 0, 0, 2, "clear", self.on_clear_click),
            ("DEL", 0, 2, 1, "delete", self.on_delete_click),
            ("/", 0, 3, 1, "operator", lambda: self.on_operator_click("/")),
            ("7", 1, 0, 1, "number", lambda: self.on_number_click("7")),
            ("8", 1, 1, 1, "number", lambda: self.on_number_click("8")),
            ("9", 1, 2, 1, "number", lambda: self.on_number_click("9")),
            ("*", 1, 3, 1, "operator", lambda: self.on_operator_click("*")),
            ("4", 2, 0, 1, "number", lambda: self.on_number_click("4")),
            ("5", 2, 1, 1, "number", lambda: self.on_number_click("5")),
            ("6", 2, 2, 1, "number", lambda: self.on_number_click("6")),
            ("-", 2, 3, 1, "operator", lambda: self.on_operator_click("-")),
            ("1", 3, 0, 1, "number", lambda: self.on_number_click("1")),
            ("2", 3, 1, 1, "number", lambda: self.on_number_click("2")),
            ("3", 3, 2, 1, "number", lambda: self.on_number_click("3")),
            ("+", 3, 3, 1, "operator", lambda: self.on_operator_click("+")),
            ("0", 4, 0, 2, "number", lambda: self.on_number_click("0")),
            (".", 4, 2, 1, "number", self.on_decimal_click),
            ("=", 4, 3, 1, "equal", self.on_equal_click),
        ]

        style_map = {
            "number": (self.BTN_NUM_BG, self.RESULT_FG, self.BTN_NUM_ACTIVE),
            "operator": (self.BTN_OP_BG, self.BTN_OP_FG, self.BTN_OP_ACTIVE),
            "clear": (self.BTN_CLEAR_BG, self.BTN_CLEAR_FG, self.BTN_CLEAR_ACTIVE),
            "delete": (self.BTN_DEL_BG, self.BTN_DEL_FG, self.BTN_DEL_ACTIVE),
            "equal": (self.BTN_EQ_BG, self.BTN_EQ_FG, self.BTN_EQ_ACTIVE),
        }

        for text, row, col, colspan, style_type, callback in buttons:
            bg_color, fg_color, active_bg = style_map[style_type]
            button = tk.Button(
                button_frame,
                text=text,
                command=callback,
                font=("Segoe UI", 16, "bold"),
                bg=bg_color,
                fg=fg_color,
                activebackground=active_bg,
                activeforeground=fg_color,
                bd=0,
                relief="flat",
                cursor="hand2",
            )
            button.grid(
                row=row,
                column=col,
                columnspan=colspan,
                sticky="nsew",
                padx=4,
                pady=4,
            )

    def _bind_keyboard(self) -> None:
        """Bind physical keyboard keys to calculator actions."""
        self.root.bind("<Key>", self.on_key_press)
        self.root.bind("<Return>", lambda event: self.on_equal_click())
        self.root.bind("<KP_Enter>", lambda event: self.on_equal_click())
        self.root.bind("<BackSpace>", lambda event: self.on_delete_click())
        self.root.bind("<Escape>", lambda event: self.on_clear_click())

    # --------------------------------------------------------------------------
    # Helper Methods for Display & Validation
    # --------------------------------------------------------------------------

    def _get_current_number_segment(self) -> str:
        """Return the active number segment after the last operator."""
        last_op_index = -1
        for op in OPERATORS:
            idx = self.expression.rfind(op)
            if idx > last_op_index:
                last_op_index = idx
        return self.expression[last_op_index + 1 :]

    def _reset_error_if_needed(self) -> None:
        """Clear error state before starting new input."""
        if self.has_error:
            self.expression = ""
            self.has_error = False
            self.result_label.configure(fg=self.RESULT_FG)

    def _set_result_text(self, text: str, is_error: bool = False) -> None:
        """Update the result text, color, and font size so long values fit cleanly."""
        if len(text) <= 12:
            font_size = 28
        elif len(text) <= 18:
            font_size = 22
        else:
            font_size = 17

        color = self.ERROR_FG if is_error else self.RESULT_FG
        self.result_label.configure(fg=color, font=("Segoe UI", font_size, "bold"))
        self.result_var.set(text)

    def _update_display(self) -> None:
        """Update the expression label and compute a dynamic result preview."""
        if not self.expression:
            self.expression_var.set("")
            self._set_result_text("0")
            return

        self.expression_var.set(format_expression_for_display(self.expression))

        # Dynamically evaluate when the expression is valid and complete
        try:
            value = evaluate_expression(self.expression)
            self._set_result_text(format_number(value))
        except ZeroDivisionError:
            self._set_result_text("Cannot divide by 0", is_error=True)
        except (ValueError, OverflowError):
            # If the user is mid-expression (e.g., "12 +"), keep the display clean
            if self.expression[-1] in OPERATORS:
                trimmed = self.expression[:-1]
                if trimmed:
                    try:
                        partial_value = evaluate_expression(trimmed)
                        self._set_result_text(format_number(partial_value))
                        return
                    except (ValueError, ZeroDivisionError, OverflowError):
                        pass
            self._set_result_text(self.expression)

    # --------------------------------------------------------------------------
    # Button & Keyboard Event Handlers
    # --------------------------------------------------------------------------

    def on_number_click(self, digit: str) -> None:
        """Handle clicks on number buttons (0-9)."""
        self._reset_error_if_needed()

        # Start a fresh expression if the previous calculation just finished
        if self.just_evaluated:
            self.expression = ""
            self.just_evaluated = False

        current_segment = self._get_current_number_segment()
        # Avoid meaningless leading zeros like "00" (unless after a decimal point)
        if current_segment == "0":
            self.expression = self.expression[:-1] + digit
        else:
            self.expression += digit

        self._update_display()

    def on_operator_click(self, operator: str) -> None:
        """Handle clicks on arithmetic operator buttons (+, -, *, /)."""
        self._reset_error_if_needed()
        self.just_evaluated = False

        if not self.expression:
            # Allow starting with '-' for negative numbers; prefix '0' for others
            if operator == "-":
                self.expression = "-"
            else:
                self.expression = f"0{operator}"
            self._update_display()
            return

        # Replace a trailing operator instead of stacking invalid operators
        if self.expression[-1] in OPERATORS:
            if len(self.expression) == 1 and self.expression[0] == "-":
                if operator != "-":
                    self.expression = f"0{operator}"
            elif (
                operator == "-"
                and self.expression[-1] in ("*", "/")
            ):
                # Allow negative second operand such as "5 * -2"
                self.expression += operator
            else:
                # Replace existing trailing operator(s)
                while self.expression and self.expression[-1] in OPERATORS:
                    self.expression = self.expression[:-1]
                if self.expression:
                    self.expression += operator
                else:
                    self.expression = "-" if operator == "-" else f"0{operator}"
        else:
            self.expression += operator

        self._update_display()

    def on_decimal_click(self) -> None:
        """Handle clicks on the decimal point button (.)."""
        self._reset_error_if_needed()

        if self.just_evaluated:
            self.expression = ""
            self.just_evaluated = False

        current_segment = self._get_current_number_segment()
        # Ignore extra decimal points inside the same number
        if "." in current_segment:
            return

        if not self.expression or self.expression[-1] in OPERATORS:
            self.expression += "0."
        else:
            self.expression += "."

        self._update_display()

    def on_clear_click(self) -> None:
        """Handle clicks on the Clear (C) button to reset the calculator."""
        self.expression = ""
        self.just_evaluated = False
        self.has_error = False
        self.expression_var.set("")
        self._set_result_text("0")

    def on_delete_click(self) -> None:
        """Handle clicks on the Delete (DEL) button to remove the last character."""
        if self.has_error:
            self.on_clear_click()
            return

        if self.just_evaluated:
            self.just_evaluated = False

        if self.expression:
            self.expression = self.expression[:-1]
            self._update_display()

    def on_equal_click(self) -> None:
        """Handle clicks on the Equal (=) button and catch calculation errors."""
        if self.has_error or not self.expression:
            return

        formatted_expr = format_expression_for_display(self.expression)

        try:
            result = evaluate_expression(self.expression)
            formatted_result = format_number(result)
            self.expression_var.set(f"{formatted_expr} =")
            self._set_result_text(formatted_result)
            self.expression = formatted_result
            self.just_evaluated = True
        except ZeroDivisionError:
            self.expression_var.set(f"{formatted_expr} =")
            self._set_result_text("Cannot divide by 0", is_error=True)
            self.has_error = True
        except OverflowError:
            self.expression_var.set(f"{formatted_expr} =")
            self._set_result_text("Overflow Error", is_error=True)
            self.has_error = True
        except ValueError:
            self.expression_var.set(formatted_expr)
            self._set_result_text("Invalid Input", is_error=True)
            self.has_error = True
        except Exception:
            self.expression_var.set(formatted_expr)
            self._set_result_text("Error", is_error=True)
            self.has_error = True

    def on_key_press(self, event: tk.Event) -> None:
        """Route keyboard input to the corresponding button handler."""
        char = event.char
        if not char:
            return

        if char in "0123456789":
            self.on_number_click(char)
        elif char in OPERATORS:
            self.on_operator_click(char)
        elif char == ".":
            self.on_decimal_click()
        elif char == "=":
            self.on_equal_click()
        elif char.lower() == "c":
            self.on_clear_click()


def main() -> None:
    """Create the Tkinter root window and start the calculator event loop."""
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
