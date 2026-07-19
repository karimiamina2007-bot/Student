from student import Student
from course import Course


class Gradebook:

    def __init__(self):
        self.students = {}
        self.courses = {}
        self.grades = {}
        self.passing_grade = 55


    # ---------------- Student ----------------

    def add_student(self, student):
        self.students[student.get_id()] = student


    def search_student(self, student_id):
        return self.students.get(student_id)


    def update_student(self, student_id, name, email):

        student = self.search_student(student_id)

        if student:
            student.set_name(name)
            student.set_email(email)
            print("Student updated successfully.")

        else:
            print("Student not found.")


    def delete_student(self, student_id):

        if student_id in self.students:

            del self.students[student_id]

            if student_id in self.grades:
                del self.grades[student_id]

            print("Student deleted successfully.")

        else:
            print("Student not found.")



    # ---------------- Course ----------------

    def add_course(self, course):

        self.courses[course.course_code] = course



    def enroll_student(self, student_id, course_code):

        if student_id in self.students and course_code in self.courses:

            self.students[student_id].enroll_course(course_code)

            self.courses[course_code].add_student(student_id)

            print("Student enrolled successfully.")

        else:

            print("Student or course not found.")




    # ---------------- Assessment ----------------

    def add_assessment(self, course_code, assessment):

        if course_code in self.courses:

            self.courses[course_code].add_assessment(assessment)

            print("Assessment added successfully.")

        else:

            print("Course not found.")




    # ---------------- Grades ----------------

    def record_grade(self, student_id, course_code, assessment_title, score):

        if student_id not in self.grades:

            self.grades[student_id] = {}


        if course_code not in self.grades[student_id]:

            self.grades[student_id][course_code] = {}


        self.grades[student_id][course_code][assessment_title] = score


        print("Grade recorded successfully.")




    def calculate_average(self, student_id, course_code):

        if student_id in self.grades:

            if course_code in self.grades[student_id]:

                scores = list(
                    self.grades[student_id][course_code].values()
                )

                if scores:

                    return sum(scores) / len(scores)


        return 0




    def get_result(self, average):

        if average >= self.passing_grade:

            return "Passed"

        return "Failed"




    # ---------------- Creative Feature 1 ----------------
    # Letter Grade System

    def get_letter_grade(self, average):

        if average >= 90:

            return "A"

        elif average >= 80:

            return "B"

        elif average >= 70:

            return "C"

        elif average >= 60:

            return "D"

        else:

            return "F"




    # ---------------- Report ----------------

    def show_report(self, student_id):

        if student_id not in self.students:

            print("Student not found.")

            return


        student = self.students[student_id]


        print("\n========== STUDENT REPORT ==========")


        student.display_info()



        if student_id in self.grades:


            for course_code in self.grades[student_id]:


                print("\nCourse:", course_code)


                for assessment, score in self.grades[student_id][course_code].items():

                    print(f"{assessment}: {score}")


                average = self.calculate_average(
                    student_id,
                    course_code
                )


                print("Average:", round(average, 2))

                print(
                    "Letter Grade:",
                    self.get_letter_grade(average)
                )

                print(
                    "Result:",
                    self.get_result(average)
                )




    # ---------------- Creative Feature 2 ----------------
    # Student Ranking System

    def student_ranking(self):

        ranking = []


        for student_id in self.grades:


            total_average = 0

            course_count = 0



            for course_code in self.grades[student_id]:


                average = self.calculate_average(
                    student_id,
                    course_code
                )


                total_average += average

                course_count += 1



            if course_count > 0:


                final_average = total_average / course_count


                ranking.append(
                    (
                        self.students[student_id].get_name(),
                        final_average
                    )
                )



        ranking.sort(
            key=lambda x: x[1],
            reverse=True
        )



        print("\n========== STUDENT RANKING ==========")



        position = 1



        for name, average in ranking:


            print(
                f"{position}. {name} - "
                f"{round(average,2)}% - "
                f"Grade: {self.get_letter_grade(average)}"
            )


            position += 1




    # ---------------- Dashboard ----------------

    def dashboard(self):

        print("\n========== DASHBOARD ==========")

        print(
            "Total Students :",
            len(self.students)
        )

        print(
            "Total Courses :",
            len(self.courses)
        )

        print(
            "Students With Grades :",
            len(self.grades)
        )