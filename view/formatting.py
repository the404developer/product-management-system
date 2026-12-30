_DIGITS = str.maketrans("0123456789,", "۰۱۲۳۴۵۶۷۸۹٬")


def fa_digits(value):
    return str(value).translate(_DIGITS)


def fa_number(value):
    return f"{int(value):,}".translate(_DIGITS)


def fa_price(value):
    return f"{fa_number(value)} تومان"
