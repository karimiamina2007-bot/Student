from student import Student
from course import Course
from assessment import Quiz, Exam, Project
from gradebook import Gradebook


gradebook = Gradebook()


def show_menu():

    print("\n===================================")
    print("   Student Gradebook & Course Manager")
    print("===================================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Add Course")
    print("4. Enroll Student")
    print("5. Add Assessment")
    print("6. Record Grade")
    print("7. View Student Report")
    print("8. View Student Ranking")     # New Feature
    print("0. Exit")
    print("===================================")



def main():

    while True:

        show_menu()

        choice = input("Choose an option: ")



        # Add Student
        if choice == "1":

            student_id = input("Student ID: ")
            name = input("Student Name: ")
            email = input("Email: ")


            student = Student(
                student_id,
                name,
                email
            )


            gradebook.add_student(student)


            print("\nStudent added successfully!")




        # View Students
        elif choice == "2":


            if len(gradebook.students) == 0:

                print("\nNo students found.")


            else:

                print("\nStudent List:")


                for student in gradebook.students.values():

                    student.display_info()

                    print("----------------------")






        # Add Course
        elif choice == "3":


            code = input("Course Code: ")

            name = input("Course Name: ")



            course = Course(
                code,
                name
            )


            gradebook.add_course(course)


            print("\nCourse added successfully!")






        # Enroll Student
        elif choice == "4":


            student_id = input("Student ID: ")

            course_code = input("Course Code: ")



            gradebook.enroll_student(
                student_id,
                course_code
            )







        # Add Assessment
        elif choice == "5":


            course_code = input("Course Code: ")



            print("\nAssessment Type:")

            print("1. Quiz")

            print("2. Exam")

            print("3. Project")



            assessment_type = input("Choose type: ")



            title = input("Assessment Title: ")

            max_score = float(
                input("Maximum Score: ")
            )



            if assessment_type == "1":


                assessment = Quiz(
                    title,
                    max_score
                )



            elif assessment_type == "2":


                assessment = Exam(
                    title,
                    max_score
                )



            elif assessment_type == "3":


                assessment = Project(
                    title,
                    max_score
                )



            else:

                print("Invalid assessment type.")

                continue




            gradebook.add_assessment(
                course_code,
                assessment
            )



            print("\nAssessment added successfully!")







        # Record Grade
        elif choice == "6":


            student_id = input("Student ID: ")

            course_code = input("Course Code: ")

            title = input("Assessment Title: ")

            score = float(
                input("Student Score: ")
            )



            gradebook.record_grade(
                student_id,
                course_code,
                title,
                score
            )



            print("\nGrade recorded successfully!")







        # Student Report
        elif choice == "7":


            student_id = input(
                "Student ID: "
            )



            print(
                "\n===== Student Report ====="
            )



            gradebook.show_report(
                student_id
            )







        # Student Ranking (Creative Feature)
        elif choice == "8":


            gradebook.student_ranking()







        # Exit
        elif choice == "0":


            print(
                "\nThank you for using Student Gradebook Manager."
            )

            print(
                "Goodbye!"
            )


            break







        else:


            print(
                "\nInvalid option. Please try again."
            )






if __name__ == "__main__":

    main()