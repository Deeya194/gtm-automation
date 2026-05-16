def segment_company(employee_count):

    if employee_count is None:
        return "SMB"

    if employee_count < 100:
        return "SMB"

    return "Enterprise"

def segment_company(employee_count):

    if employee_count < 1000:
        return "SMB"

    return "Enterprise"