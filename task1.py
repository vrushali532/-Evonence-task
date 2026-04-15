def validate_data(data):
    invalid_entries = []
    
    for entry in data:
        # Check if 'age' exists and is an integer
        if "age" not in entry or not isinstance(entry["age"], int):
            invalid_entries.append(entry)
    
    return invalid_entries