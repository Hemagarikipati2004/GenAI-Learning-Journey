class Demo:
    
    def method1(self):
        print("Method 1")

    def method2(self):
        print("Method 2")

    def method3(self):
        print("Method 3")

    def method4(self):
        print("Method 4")

    def method5(self):
        print("Method 5")

    def method6(self):
        print("Method 6")

    def method7(self):
        print("Method 7")

    def method8(self):
        print("Method 8")

    def method9(self):
        print("Method 9")

    def method10(self):
        print("Method 10")

    def all_methods(self):

        methods = [
            self.method1,
            self.method2,
            self.method3,
            self.method4,
            self.method5,
            self.method6,
            self.method7,
            self.method8,
            self.method9,
            self.method10
        ]

        for method in methods:
            choice = input("Do you want to execute this method? yes/no: ")

            if choice == "yes":
                method()


obj = Demo()
obj.all_methods()