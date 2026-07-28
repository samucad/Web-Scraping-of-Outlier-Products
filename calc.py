def calc_min_value(value: list) -> list:

    division_ = round(len(value) / 2)
    value.sort(key=lambda x: x['accuracy'], reverse=True)
    value = value[:division_]

    return value



    

    
"""    new_list = [n['accuracy'] for n in value]
    new_list.sort()
    division_ = len(new_list) / 2
    new_list = new_list[:division_]"""
