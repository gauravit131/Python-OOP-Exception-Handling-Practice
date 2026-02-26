class InsufficientBalanceError(Exception):
    pass

balance = 1000
amount = 2000

try:
    if amount > balance:
        raise InsufficientBalanceError("Not enough balance")
except InsufficientBalanceError as e:
    print(e)