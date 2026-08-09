import csv
from openpyxl import Workbook

csv_file = "attendance.csv"
excel_file = "attendance.xlsx"

workbook = Workbook()
sheet = workbook.active
sheet.title = "Attendance"

with open(csv_file, "r", newline="") as file:
    reader = csv.reader(file)

    for row in reader:
        sheet.append(row)

workbook.save(excel_file)

print("Attendance exported successfully!")