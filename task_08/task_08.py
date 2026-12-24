def withdraw(balance: int | float, amount: int | float) -> int | float:
    for value in (balance, amount):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError

    if amount <= 0:
        raise ValueError("Сумма должна быть положительной")
    if amount > balance:
        raise ValueError("Недостаточно средств")

    return balance - amount