def class_name_changer(cls, new_name):
    if (not new_name
            or not ("A" <= new_name[0] <= "Z")
            or not new_name.isascii()
            or not new_name.isalnum()):
        raise ValueError("Invalid class name")

    cls.__name__ = new_name
