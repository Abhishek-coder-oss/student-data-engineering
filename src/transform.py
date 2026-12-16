import pandas as pd
file_path = "data/raw/students.csv"
students = pd.read_csv(file_path)
print("BEFORE CLEANING")
print(students)
students = students.drop_duplicates(subset=["email"], keep="first")
students = students.dropna(subset=["name"])
students["marks"] = students["marks"].fillna(
    students["marks"].mean()
)
output_path = "data/processed/cleaned_students.csv"
students.to_csv(output_path, index=False)
print("\nAFTER CLEANING")
print(students)
print("\nMISSING VALUES AFTER CLEANING")
print(students.isnull().sum())
print("\nCLEANED DATA SAVED SUCCESSFULLY!")
