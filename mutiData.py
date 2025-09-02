# DICTIONARY

def print_dictionary():
    dict_data = {
        'name': 'Vikash',
        'age': '35',
        'profession': 'Software Engineer',
        'address': 'Bangalore, Karnataka'
    }
    print(f'This is dictionary data {dict_data}')
    print(f'Access dictionary data using get:  {dict_data.get("profession")}')
    print(f'Here are the keys sitting inside dictionary : {dict_data.keys()}')
    print(f'Here are the values sitting inside dictionary : {dict_data.values()}')
    old_profession = dict_data.get('profession')
    dict_data["profession"] = "Software Engineer III"
    print(f"Update dictionary data profession from: {old_profession} to {dict_data['profession']}")
    print(f'Update dictionary with date of birth : {dict_data.update({'DOB': '1990'}), dict_data.get('DOB')}, the new dictionary is {dict_data}')

    for x, y in dict_data.items():
        print(f'Dictionary items after iteration: {x.capitalize()}, {y}')

    deleted_value = dict_data.pop("DOB", None)
    print(f"Deleted item 'DOB' with value: {deleted_value} from dictionary")
    print(f'Dictionary after deletion of DOB : {dict_data}')

if __name__ == '__main__':
    print_dictionary()