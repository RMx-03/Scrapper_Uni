import pandas as pd
from typing import List, Dict, Any

def export_to_excel(universities: List[Dict[str, Any]], courses: List[Dict[str, Any]], filename: str = "universities_and_courses.xlsx"):
    """
    Exports the scraped universities and courses into a relational Excel format.
    
    Expected format for universities:
    [
      {
         "university_id": 1,
         "university_name": "...",
         "country": "...",
         "city": "...",
         "website": "..."
      },
      ...
    ]
    
    Expected format for courses:
    [
      {
         "course_id": 1,
         "university_id": 1,
         "course_name": "...",
         "level": "...",
         "discipline": "...",
         "duration": "...",
         "fees": "...",
         "eligibility": "..."
      },
      ...
    ]
    """
    df_uni = pd.DataFrame(universities)
    df_courses = pd.DataFrame(courses)

    # Reorder columns to ensure they match exactly what's requested
    uni_cols = ["university_id", "university_name", "country", "city", "website"]
    course_cols = ["course_id", "university_id", "course_name", "level", "discipline", "duration", "fees", "eligibility"]

    # Fill any missing columns just in case
    for col in uni_cols:
        if col not in df_uni.columns:
            df_uni[col] = "N/A"
            
    for col in course_cols:
        if col not in df_courses.columns:
            df_courses[col] = "N/A"
            
    df_uni = df_uni[uni_cols]
    df_courses = df_courses[course_cols]

    # Clean data: Replace None with N/A
    df_uni = df_uni.fillna("N/A")
    df_courses = df_courses.fillna("N/A")

    # Save to Excel
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df_uni.to_excel(writer, sheet_name='Universities', index=False)
        df_courses.to_excel(writer, sheet_name='Courses', index=False)

    print(f"Data successfully exported to {filename}!")
