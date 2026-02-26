from scraper import run_all_scrapers
from exporter import export_to_excel

def main():
    print("Starting Web Scraping for Universities and Courses...")
    universities, courses = run_all_scrapers()
    
    print(f"Scraped {len(universities)} universities and {len(courses)} courses.")
    print("Exporting data to Excel...")
    export_to_excel(universities, courses, "universities_and_courses.xlsx")
    
if __name__ == "__main__":
    main()
