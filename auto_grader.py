class BatchGrader:
    def process_grades(self, assignment_list, student_profile):
        for assignment in assignment_list:
            assignment.get_details()
            score = assignment.grade_work()
            student_profile.add_points(score)
            print(f"  -> Earned {score} points\n")