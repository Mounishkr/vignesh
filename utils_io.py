import pandas as pd
from docx import Document

def load_csv(file):
    """Load CSV file into DataFrame."""
    return pd.read_csv(file)

def save_csv(df):
    """Convert DataFrame to CSV bytes for download."""
    return df.to_csv(index=False).encode('utf-8')
