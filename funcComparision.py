import re

#Scans through the list of Students scores and name
def read_student_file(filename):
    try:
        with open (filename, "r") as f:               
            return f.readlines()
    except FileNotFoundError:
    	print(f'File does not open: {filename}')


#Gets the student's name and grade
def parse_students(data_list):
    student_dict = {}
    for line in data_list:
        match = re.match(r'^([^,]+),\s*([^,]+),\s*(.+)$', line.strip())
        if match:
            last_name = match.group(1).strip()       
            first_name = match.group(2).strip()            
            name = str(last_name + ', ' + first_name)           
            scores_str = match.group(3).strip()           
            scores = [float(score) for score in re.findall(r'\d+', scores_str)]           
            student_dict[name] = scores    
    return student_dict

#Generates the student's grade
def computer_letter_grade(scores):
    average_score = sum(scores) / len(scores)       
    if average_score >= 9.0:
        letter_grade = "A"
    elif average_score >= 8.0:
        letter_grade = "B"
    elif average_score >= 7.0:
         letter_grade = "C"
    elif average_score >= 6.0:
        letter_grade = "D"
    else:
            letter_grade = "F"
    return letter_grade
        

#Alphabetized the student's last name in order
def sort_students(student_dict):
    result = []
    for key in student_dict.keys():
        result.append(tuple(key.split(",") + student_dict[key]))
    return sorted(result, key=lambda x: x[1], reverse=False)
    

#Outputs the student name and grade
def print_students_grades(student_dict):
    print(student_dict)
    for key, values in student_dict.items():
        last_name, first_name = key.split(",")
        letter_grade = computer_letter_grade(values)
        print(f'last name: {last_name}  first name: {first_name} → Grade: {letter_grade}')
       

#Outputs out the grade of the searched student
def find_student_grade(student_dict, target_name):
    for student in student_dict:
        if (target_name.lower() == student[0].lower()):
            print(student[0])
            #print(f"{student['last_name']}'s grade is {student['letter_grade']}")
            #return student
    print("Student not found.")
    return None
    
if __name__ == "__main__":
    data_list = read_student_file("Students.txt")
    student_dict = parse_students(data_list)
    #computer_letter_grade(_dict)
    sorted_students = sort_students(student_dict)
    print_students_grades(student_dict) 
    target_name = input("Enter the student's name to find their grade: ")
    find_student_grade(student_dict, target_name)
