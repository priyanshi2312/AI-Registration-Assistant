import re


def validate_name(name):
    """
    Name should contain only alphabets and spaces.
    """

    if re.fullmatch(r"[A-Za-z ]{2,50}", name):
        return True

    return False


def validate_email(email):
    """
    Checks if email is valid.
    """

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}$'

    return re.fullmatch(pattern, email) is not None


def validate_phone(phone):
    """
    Phone number should contain exactly 10 digits.
    """

    return re.fullmatch(r"\d{10}", phone) is not None


def validate_year(year):
    """
    Only 1,2,3,4 are allowed.
    """

    return year in ["1", "2", "3", "4"]


if __name__ == "__main__":

    print(validate_name("Priyanshi Trehan"))

    print(validate_email("abc@gmail.com"))

    print(validate_phone("9876543210"))

    print(validate_year("3"))