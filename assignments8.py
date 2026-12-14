
def calculate_fine(late_days, book_type="standard", is_premium=False):

    if book_type == "standard":
        if late_days <= 5:
            fine = late_days * 5
        else:
            fine = 25 + (late_days - 5) * 10

    elif book_type == "reference":
        fine = late_days * 20

    else:
        return "Invalid book type"

    if is_premium:
        fine = fine * 0.8

    return fine


print(calculate_fine(8))
print(calculate_fine(9))
print(calculate_fine(6, "reference"))
print(calculate_fine(4, "standard", True))
