class Persona():
  def __init__ (self, nombres, apellidos="", edad=""):
    self.nombres = nombres
    self.apellidos=apellidos
    self.edad=edad

p1 = Persona("Juan")
print(p1)