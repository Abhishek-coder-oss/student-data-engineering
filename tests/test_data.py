import pandas as pd
students = pd.read_csv(
    "data/processed/cleaned_students.csv"
)
assert students["name"].notnull().all(), "Missing names found!"
assert students["email"].is_unique, "Duplicate emails found!"
assert students["marks"].between(0, 100).all(), "Invalid marks found!"
assert students["student_id"].is_unique, "Duplicate student IDs found!"
assert len(students) == 8, "Unexpected number of records!"
print("All data validation tests passed!")
