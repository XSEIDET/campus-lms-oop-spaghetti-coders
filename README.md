# Campus LMS

A simple Learning Management System made in Python for our SA Practical 1 and 2. It uses the Four Pillars of OOP.

**Team Spaghetti Coders**
- Member A: Yoanna Cabatingan
- Member B: Rav Calimutan
- Member C: Ethan Abuton

## Files

- `base_task.py` - the blueprint for all tasks (Abstraction)
- `student.py` - the student's profile and score (Encapsulation)
- `portal.py` - the submission portal with a deadline lock (Encapsulation)
- `quiz_task.py` - the Quiz task (Inheritance)
- `essay_task.py` - the Essay task (Inheritance)
- `auto_grader.py` - grades all tasks automatically (Polymorphism)
- `main.py` - runs the tests and the demo

## How to Run

```
python main.py
```

On Windows, use `py main.py` if `python` doesn't work.

## What It Shows

- Negative points and scores over the maximum are blocked.
- The portal blocks submissions after the deadline.
- The auto-grader grades a mix of quizzes and essays and gives a total score of 92.0.