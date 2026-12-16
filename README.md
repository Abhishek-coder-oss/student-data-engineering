# Student Data Engineering & ETL Pipeline

An end-to-end Data Engineering project that extracts student records from CSV files, cleans and transforms the data using Python and Pandas, and loads the processed records into a PostgreSQL database.

## Project Overview

This project demonstrates the fundamentals of building an ETL (Extract, Transform, Load) pipeline using Python, Pandas, SQLAlchemy and PostgreSQL.

The pipeline automates the movement of student data from raw CSV files into a structured relational database.

## Architecture

```text
          Raw Student Data
             (CSV File)
                 |
                 v
             EXTRACT
              Python
              Pandas
                 |
                 v
            TRANSFORM
          Data Cleaning
        Duplicate Removal
        Missing Value Handling
                 |
                 v
               LOAD
             SQLAlchemy
                 |
                 v
            PostgreSQL
                 |
                 v
            SQL Analysis
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | ETL pipeline development |
| Pandas | Data extraction and cleaning |
| PostgreSQL | Relational database |
| SQLAlchemy | Database connectivity |
| SQL | Data analysis |
| Git | Version control |
| GitHub | Project hosting |

## Project Structure

```text
student-data-engineering/
│
├── data/
│   ├── raw/
│   │   └── students.csv
│   └── processed/
│       └── cleaned_students.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
│
├── sql/
│   └── analysis.sql
│
├── tests/
│   └── test_data.py
│
├── logs/
├── requirements.txt
├── README.md
└── .gitignore
```

## ETL Pipeline Features

### 1. Extract
- Reads student records from CSV files.
- Uses Pandas to load the dataset.
- Inspects dataset structure and missing values.

### 2. Transform
- Removes duplicate email records.
- Handles missing student names.
- Fills missing marks using the average marks.
- Saves the cleaned dataset as a new CSV file.

### 3. Load
- Connects Python to PostgreSQL using SQLAlchemy.
- Creates a students table.
- Loads the cleaned records into the database.

### 4. SQL Analysis
- Counts total student records.
- Calculates average, highest and lowest marks.
- Performs department-wise analysis.
- Identifies students scoring above a specified mark.

### 5. Automation and Monitoring
- Executes the ETL scripts through a master Python script.
- Records pipeline execution details in a log file.
- Handles pipeline execution errors.

### 6. Data Validation
- Checks missing student names.
- Checks duplicate email addresses.
- Validates marks.
- Checks student ID uniqueness.
- Verifies the expected record count.

## Installation and Setup

### Prerequisites
- Python 3.x
- PostgreSQL
- pgAdmin 4
- Git

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

```bash
cd student-data-engineering
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Create PostgreSQL database

Create a database named:

`student_database`

Ensure PostgreSQL is running locally.

### Step 5: Run the pipeline

```bash
python src/main.py
```

Enter your PostgreSQL password when prompted.

## Database Verification

After successful execution, verify the records using:

```sql
SELECT * FROM students;
```

Check the total number of records:

```sql
SELECT COUNT(*) FROM students;
```

## Data Validation

Run the validation script:

```bash
python tests/test_data.py
```

## Learning Outcomes

Through this project, I practised:

- Building an ETL pipeline using Python.
- Working with structured datasets.
- Performing data cleaning and transformation.
- Connecting Python applications to PostgreSQL.
- Writing SQL queries for data analysis.
- Automating data processing workflows.
- Implementing basic data validation and logging.
- Using Git and GitHub for version control.

## Author

**Abhishek Satheesh Nair**

BCA Graduate | Aspiring Data Engineer

GitHub: Add your GitHub profile URL here.

---

*This project was developed as a hands-on learning project to strengthen practical Data Engineering skills.*