class Course_info:
  collegeName = "Saraswati College of Engineering"
  clg_nm = "bvdu"
  def __init__(self, course_name, duration):
    self.course_name = course_name
    self.duration = duration

  def showInfo(self):
    print(
        f"My course is {self.course_name} of duration {self.duration} years at"
        f" {self.collegeName} "
    )


c1 = Course_info("BE AIML", 4)
c1.showInfo()

c2 = Course_info("BE Computer Science", 4)
c2.showInfo()
