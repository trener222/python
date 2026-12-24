class AppError(Exception):
    pass


class ValidationError(AppError):
    pass


class DataFormatError(AppError):
    pass


def parse_grade(value: object) -> int:
    if isinstance(value, (bool, float)):
        raise DataFormatError

    try:
        grade = int(value)
    except (ValueError, TypeError) as error:
        raise DataFormatError from error

    if grade < 1 or grade > 5:
        raise ValidationError

    return grade