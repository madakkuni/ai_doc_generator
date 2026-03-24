import zipfile
import os

def extract_zip(file, extract_to="temp"):
    os.makedirs(extract_to, exist_ok=True)
    with zipfile.ZipFile(file, 'r') as zip_ref:
        zip_ref.extractall(extract_to)
    return extract_to