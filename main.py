import sqlite3
conn = sqlite3.connect("biomed_study.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS Patients (
    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    age INTEGER CHECK(age >= 18 AND age <= 90),
    gender TEXT CHECK(gender IN ('Male', 'Female', 'Other')),
    enrollment_date TEXT NOT NULL
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS Clinical_Visits (
    visit_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    visit_date TEXT NOT NULL,
    systolic_bp INTEGER,
    diastolic_bp INTEGER,
    blood_glucose_mmol_L REAL,
    notes TEXT,
    FOREIGN KEY (patient_id)
        REFERENCES Patients(patient_id)
        ON DELETE CASCADE
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS Samples (
    sample_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    collection_date TEXT NOT NULL,
    sample_type TEXT CHECK(sample_type IN ('Blood', 'Serum', 'Plasma', 'Urine')),
    storage_location TEXT,
    FOREIGN KEY (patient_id)
        REFERENCES Patients(patient_id)
        ON DELETE CASCADE
)
""")


conn.commit()


#patients input table
patients = [
    ("Talha Faisal", 45, "Male", "2024-01-15"),
    ("Abdur Rehman", 60, "Male", "2024-02-01"),
    ("Umair Tahir", 35, "Other", "2024-02-20")
]

cursor.executemany("""
INSERT INTO Patients (full_name, age, gender, enrollment_date)
VALUES (?, ?, ?, ?)
""", patients)

#patients Visits table
visits = [
    (1, "2024-02-10", 150, 95, 8.2, "Elevated BP"),
    (1, "2024-03-10", 138, 88, 7.9, "Improving"),
    (2, "2024-02-15", 160, 100, 9.1, "Hypertension noted"),
    (3, "2024-03-01", 120, 80, 6.5, "Normal visit")
]

cursor.executemany("""
INSERT INTO Clinical_Visits
(patient_id, visit_date, systolic_bp, diastolic_bp, blood_glucose_mmol_L, notes)
VALUES (?, ?, ?, ?, ?, ?)
""", visits)


#sample Table
samples = [
    (1, "2024-02-10", "Blood", "Fridge A-01"),
    (1, "2024-03-10", "Serum", "Fridge A-02"),
    (2, "2024-02-15", "Plasma", "Biobank Rack 5"),
    (2, "2024-02-15", "Urine", "Fridge B-03"),
    (3, "2024-03-01", "Blood", "Fridge C-01")
]

cursor.executemany("""
INSERT INTO Samples
(patient_id, collection_date, sample_type, storage_location)
VALUES (?, ?, ?, ?)
""", samples)

conn.commit()

#You are checking that patients were inserted correctly and reading data from the database.
print("\nAll patients:")
cursor.execute("""
SELECT patient_id, full_name, age, enrollment_date
FROM Patients
""")

for row in cursor.fetchall():
    print(row)


#You are joining Patients and Clinical_Visits to see visits for a specific patient.
print("\nVisits for patient_id = 1:")
cursor.execute("""
SELECT p.full_name, v.visit_date, v.systolic_bp, v.diastolic_bp
FROM Patients p
JOIN Clinical_Visits v
ON p.patient_id = v.patient_id
WHERE p.patient_id = ?
""", (1,))

for row in cursor.fetchall():
    print(row)


#You are finding patients who have high systolic blood pressure in any visit.
print("\nPatients with systolic BP > 140:")
cursor.execute("""
SELECT DISTINCT p.full_name, v.systolic_bp
FROM Patients p
JOIN Clinical_Visits v
ON p.patient_id = v.patient_id
WHERE v.systolic_bp > ?
""", (140,))

for row in cursor.fetchall():
    print(row)


#Modifying existing data in the Samples table.
cursor.execute("""
UPDATE Samples
SET storage_location = ?
WHERE sample_id = ?
""", ("Biobank Rack 9", 1))

conn.commit()
print("\nSample storage location updated.")


#You are deleting a patient and testing ON DELETE CASCADE.
cursor.execute("""
DELETE FROM Patients
WHERE patient_id = ?
""", (2,))

conn.commit()
print("\nPatient deleted (cascade applied).")

conn.close()
print("\nDatabase connection closed.")
