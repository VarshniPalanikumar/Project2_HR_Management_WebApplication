import openpyxl
import os

def get_login_data():
    file_path = os.path.join("test_data", "login_data.xlsx")
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook.active

    data = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        data.append({
            "username"       : row[0],
            "password"       : row[1],
            "expected_result": row[2]
        })
    return data