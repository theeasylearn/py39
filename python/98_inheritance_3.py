#multi level inheritance 
#parent/super/base class 
class Person:
    #define constructor
    def __init__(self,name):
        #instance variable
        self.name = name
        print("Person class constructor called...") #1
    def walk(self):
        print(self.name," can walk")
    def talk(self):
        print(self.name," can talk")

# derived class (must contain constructor because parent class has constructor)
class Student(Person):
    def __init__(self, name,language):
        super().__init__(name) #calling parent class constructor
        #instance variable
        self.language = language
        print("Student class constructor called") #2
    def read(self):
        print(self.name, " can read ",self.language)
    def write(self):
        print(self.name, " can write in ",self.language)
    def whatICanDo(self):
        #calling parent class function
        super().walk()
        super().talk()
        self.read()
        self.write()

#leaf class (must contain constructor because parent class has constructor)
class Developer(Student):
    def __init__(self, name, language,platform):
        super().__init__(name, language) #calling parent class constructor
        self.platform = platform
        print("Developer class constructor called") #3
    def code(self):
        print(self.name , "can write code in ",self.platform)
    def debug(self):
        print(self.name, " can debug code in ", self.platform)
    #Method Overidding
    def whatICanDo(self):
        super().whatICanDo()
        self.code()
        self.debug()

#object-name = ClassName()

d1 = Developer('Ankit Patel','English','Python') #call constructor of Developer 
d1.whatICanDo()
d1.code()
d1.debug()