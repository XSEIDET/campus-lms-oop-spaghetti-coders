from student import StudentProfile
from portal import CoursePortal
from quiz_task import Quiz
from essay_task import Essay
from auto_grader import BatchGrader


print("=== PRACTICAL 1: INTEGRATION TESTS ===\n")

# ---------- Test 1: Negative points are blocked ----------
print("--- Test 1: StudentProfile blocks negative points ---")
student = StudentProfile("Ethan Abuton", "2026-001")
student.add_points(85)
print(f"Current Score: {student.get_current_score()}")

try:
    student.add_points(-15)
except ValueError as e:
    print(f"Blocked negative points: {e}")

print(f"Score after blocked attempt: {student.get_current_score()}\n")

# ---------- Test 2: Scores over the maximum are blocked ----------
print("--- Test 2: StudentProfile blocks scores over the maximum ---")
try:
    student.add_points(50)  # 85 + 50 = 135, over the 100 limit
except ValueError as e:
    print(f"Blocked score over the maximum: {e}")

print(f"Score after blocked attempt: {student.get_current_score()}\n")

# ---------- Test 3: total_score is truly private ----------
print("--- Test 3: total_score is private ---")
try:
    print(student.__total_score)
except AttributeError:
    print("Cannot access private total_score directly.\n")

# ---------- Test 4: Portal blocks late submissions ----------
print("--- Test 4: CoursePortal blocks submissions after lock_portal() ---")
portal = CoursePortal("CS3 Object-Oriented Programming")
portal.accept_submission(student.student_name)

portal.lock_portal()

try:
    portal.accept_submission(student.student_name)
except ValueError as e:
    print(f"Blocked late submission: {e}")

# ---------- PRACTICAL 2: Finals Week grading queue ----------
print("\n=== PRACTICAL 2: FINALS WEEK GRADING QUEUE ===\n")

# Max is 110 because the four tasks add up to 110 points
finals_student = StudentProfile("Maria Santos", "2026-002", max_total_points=110)

finals_portal = CoursePortal("CS3 Finals Week")
finals_portal.accept_submission(finals_student.student_name)

quiz1 = Quiz("OOP Quiz", 40, 20)
quiz1.submit_work(15)           # 15/20 -> 30.0

quiz2 = Quiz("Git Quiz", 10, 5)
quiz2.submit_work(4)            # 4/5 -> 8.0

essay1 = Essay("Pillars of OOP", 30, 300)
essay1.submit_work(350)         # meets minimum -> 30

essay2 = Essay("Git Reflection", 30, 300)
essay2.submit_work(200)         # under minimum -> 24.0

queue = [quiz1, essay1, quiz2, essay2]   # mixed stack
print()
BatchGrader().process_grades(queue, finals_student)