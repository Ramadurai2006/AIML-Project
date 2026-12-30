
from openpyxl import Workbook

workbook = Workbook()

sheet = workbook.active
sheet.title = "Image Collection Log"

headers = [
    "Image Name",
    "Category",
    "Collection Date",
    "Image Count",
    "Lighting",
    "Background",
    "Camera Angle"
]

sheet.append(headers)

workbook.save(
    "dataset/dataset_documentation/image_collection_log.xlsx"
)

print("Excel collection log created successfully!")
