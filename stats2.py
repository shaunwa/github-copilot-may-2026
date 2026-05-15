def create_dict(keys, values):
    """
    Create a dictionary from two lists: one of keys and one of values.
    
    Args:
        keys (list): A list of keys
        values (list): A list of values
    
    Returns:
        dict: A dictionary mapping each key to its corresponding value
    """
    return dict(zip(keys, values))

