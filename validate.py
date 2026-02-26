import pandas as pd

def validate_excel():
    print("Validating universities_and_courses.xlsx...")
    try:
        df_uni = pd.read_excel("universities_and_courses.xlsx", sheet_name="Universities")
        df_course = pd.read_excel("universities_and_courses.xlsx", sheet_name="Courses")
    except Exception as e:
        print("Failed to read Excel:", e)
        return

    # Check Columns
    expected_uni = ["university_id", "university_name", "country", "city", "website"]
    expected_course = ["course_id", "university_id", "course_name", "level", "discipline", "duration", "fees", "eligibility"]
    
    print(f"Uni cols match: {list(df_uni.columns) == expected_uni}")
    print(f"Course cols match: {list(df_course.columns) == expected_course}")

    # Check Uniqueness
    print(f"Uni IDs unique: {df_uni['university_id'].is_unique}")
    print(f"Course IDs unique: {df_course['course_id'].is_unique}")

    # Check Relational Integrity
    valid_uni_ids = set(df_uni['university_id'])
    course_uni_ids = set(df_course['university_id'])
    print(f"Relational Integrity (All courses link to valid Uni): {course_uni_ids.issubset(valid_uni_ids)}")

    # Check counts
    print(f"Total Universities: {len(df_uni)} (Expected 5-10)")
    print(f"Total Courses: {len(df_course)}")
    
    # Check Courses per Uni
    print("\nCourses per university:")
    counts = df_course['university_id'].value_counts()
    for uid, count in counts.items():
        name = df_uni[df_uni['university_id'] == uid]['university_name'].values[0]
        print(f"  {name}: {count} courses")

if __name__ == "__main__":
    validate_excel()
