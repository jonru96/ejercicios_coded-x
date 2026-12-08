class Student: 
  def __init__(self, name, year, gpa, enrolled):
    self.name = name
    self.year = year
    self.gpa = gpa
    self.enrolled = enrolled

daniel = Student('Daniel Li', 10, 4.0, True)

class City:
  def __init__(self, name, country, population, landmarks):
    self.name = name
    self.country = country
    self.population = population
    self.landmarks = landmarks
bilbao = City('Bilbao', 'Spain', 390_000, ['Gaztelugatxe', 'Kirruli'])
print(vars(bilbao))  
budapest = City('Budapest', 'Hungary', 170_000, ['Pannonhalma', 'Buda Castle'])


