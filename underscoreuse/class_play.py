class TestClass:
    def __init__(self, name):
        self.__attribute = name
    def __method(self):
        print(self.__attribute)


sample_isnstance = TestClass("Hello")
print(vars(sample_isnstance))