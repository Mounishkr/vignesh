def remove_vowels(name):
    """Remove vowels from a single name."""
    vowels = "aeiouAEIOU"
    return "".join(ch for ch in str(name) if ch not in vowels)

def process_names(df):
    """
    Remove vowels from all rows in 'name' column.
    Adds a new column 'name_no_vowels'.
    """
    df_copy = df.copy()
    df_copy['name_no_vowels'] = df_copy['name'].apply(remove_vowels)
    return df_copy
