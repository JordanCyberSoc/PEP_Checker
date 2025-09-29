import sys, os.path,csv , os
import pandas as pd
def change_all_entr_col_df_lowercase(df:pd.DataFrame,column:str):
    for i,m in df.iterrows():
        df.loc[i,column] = df.loc[i,column].lower()

def get_data_from_google_form():
    
    # Convert Google form with columns Full Name, Student Number and Email to pandas dataframe
    df = pd.read_csv(sys.argv[1])

    change_all_entr_col_df_lowercase(df,'Email')

    # Deletes any entry with a duplicate email
    emails = df.drop_duplicates(subset=['Email'],keep=False)
    return emails
def csv_to_student_check_dict(file_path):
    """
    Reads a CSV file and returns a dictionary where:
      - Keys are emails
      - Values are 'has_checked' values (e.g., True/False or 'yes'/'no')

    Assumes the CSV has headers: 'student_number' and 'has_checked'.
    """
    student_dict = {}

    with open(file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            email = row['Buyer email'].lower()
            has_checked = row['Checked in']
            student_dict[email] = has_checked == "Checked in"

    return student_dict
def main():
    google_form = get_data_from_google_form()
    humanatix_attendees = csv_to_student_check_dict(sys.argv[2])
    results = pd.DataFrame(columns=["First Name","Last Name","Student Number"])

    pep_count = 0

    print(google_form)
    for i,row in google_form.iterrows():
        print(row)
        if humanatix_attendees.get(row["Email"],False):
            results.loc[pep_count] = [row['First Name'],row['Last Name'],row['SID']]
            pep_count+=1
    
    if not os.path.exists("./out"):
        os.makedirs("./out")
    results.to_excel("./out/PEP.xlsx",index=False)
    results.to_csv("./out/PEP.csv",index=False)
    print("Done! Saved as PEP.csv, and PEP.xlsx")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise RuntimeError("""Program must be run in the following format:\n
                           python3 workshop.py <GOOGLE_FORM> <HUMANATIX_ATTENDEES_FILE>""")
    
    if not os.path.exists(sys.argv[1]):
        raise FileNotFoundError("Google Form File doesn't exist")
    if not os.path.exists(sys.argv[2]):
        raise FileNotFoundError("Humanatix Attendees File doesn't exist")
    
    main()