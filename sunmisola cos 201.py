# NAME: EMMANUEL SUNMISOLA PRECIOUS
# MATRIC NO: BU24CYB1027
# DEPARTMENT: CYBER SECURITY
# COUSE CODE: COS 201
import sys

DEFAULT_NAME = "Sunmisola Emmanuel Precious"

def compute_tax(status: int, income: float) -> float:
    # 2009 tax brackets
    brackets = {
        0: (  # Single
            [8350, 33950, 82250, 171550, 372950, float('inf')],
            [0.10, 0.15, 0.25, 0.28, 0.33, 0.35],
        ),
        1: (  # Married filing jointly or qualifying widow(er)
            [16700, 67900, 137050, 208850, 372950, float('inf')],
            [0.10, 0.15, 0.25, 0.28, 0.33, 0.35],
        ),
        2: (  # Married filing separately
            [8350, 33950, 68525, 104425, 186475, float('inf')],
            [0.10, 0.15, 0.25, 0.28, 0.33, 0.35],
        ),
        3: (  # Head of household
            [11950, 45500, 117450, 190200, 372950, float('inf')],
            [0.10, 0.15, 0.25, 0.28, 0.33, 0.35],
        ),
    }

    if status not in brackets:
        raise ValueError("Invalid filing status")

    limits, rates = brackets[status]
    tax = 0.0
    lower = 0.0
    for upper, rate in zip(limits, rates):
        if income <= lower:
            break
        taxable = min(income, upper) - lower
        if taxable > 0:
            tax += taxable * rate
        lower = upper
        if upper == float('inf'):
            break
    return tax


def prompt_and_run():
    try:
        name = input(f"Enter your name (default: {DEFAULT_NAME}): ").strip()
        if not name:
            name = DEFAULT_NAME
    except Exception:
        name = DEFAULT_NAME

    try:
        status_str = input(f"{name}, enter filing status (0=single, 1=married filing jointly, 2=married filing separately, 3=head of household): ").strip()
        status = int(status_str)
    except Exception:
        print("Invalid status input. Enter 0, 1, 2, or 3.")
        return

    try:
        income_str = input(f"{name}, enter taxable income: ").strip().replace(',', '')
        income = float(income_str)
        if income < 0:
            raise ValueError()
    except Exception:
        print("Invalid income. Enter a non-negative number (optionally with commas).")
        return

    tax = compute_tax(status, income)
    print(f"{name}, tax is: ${tax:,.2f}")


if __name__ == '__main__':
    prompt_and_run()
