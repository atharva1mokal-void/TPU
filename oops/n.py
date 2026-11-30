class Course_info:
  collegeName = "Saraswati College of Engineering"


  def __init__(self, course_name, duration, college_name=None):
    self.course_name = course_name
    self.duration = duration
    self.college_name = college_name if college_name else self.collegeName

  def showInfo(self):
    print(
        f"My course is {self.course_name} of duration {self.duration} years at"
        f" {self.college_name}"
    )

  def course_details(self):
    return (
        f"{self.course_name} ({self.duration} years) - {self.college_name}"
    )


# Course_info objects
c1 = Course_info("BE AIML", 4)
c1.showInfo()

c2 = Course_info("BE Computer Science", 4, Course_info.collegeName)
c2.showInfo()

# Creating objects from Course_info (matching your later snippet)
my_course = Course_info("IT", 4)
my_course2 = Course_info("BE", 5)

# Access attributes and methods
print(my_course.course_name)
print(my_course.duration)

print(my_course.course_details())
print(my_course2.course_details())