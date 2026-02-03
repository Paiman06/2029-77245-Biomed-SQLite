# Biomedical SQLite Database

## Purpose
This project implements a simple relational database to manage a small-scale biomedical research study on a chronic disease (e.g., diabetes or hypertension).  
The database stores information about patients enrolled in the study, their clinical visits, and biological samples collected during follow-ups. The goal is to demonstrate database design, data integrity constraints, and basic CRUD operations using SQLite in Python.

## Tables and Relationships
The database consists of three interconnected tables:

1. **Patients**  
   - Stores core participant information.  
   - Columns: `patient_id` (auto-increment primary key), `full_name`, `age`, `gender`, `enrollment_date`.  
   - Age and gender are constrained to valid values.  

2. **Clinical_Visits**  
   - Records follow-up visits of patients.  
   - Columns: `visit_id` (primary key), `patient_id` (foreign key referencing Patients), `visit_date`, `systolic_bp`, `diastolic_bp`, `blood_glucose_mmol_L`, `notes`.  
   - `ON DELETE CASCADE` ensures visits are automatically removed if the patient is deleted.  

3. **Samples**  
   - Tracks biological samples collected from patients.  
   - Columns: `sample_id` (primary key), `patient_id` (foreign key referencing Patients), `collection_date`, `sample_type` (Blood, Serum, Plasma, Urine), `storage_location`.  
   - `ON DELETE CASCADE` ensures samples are automatically removed if the patient is deleted.  

**Relationships:**  
- Each patient can have multiple clinical visits and multiple samples.  
- Foreign keys enforce referential integrity and cascading deletes.

## How to Run
1. Ensure Python 3 is installed on your system.
2. Place the `main.py` script (or `biomed_db.py`) and optionally `biomed_study.db` in the same folder.
3. Open a terminal in that folder.
4. Run the script using:
   ```bash
   python main.py
