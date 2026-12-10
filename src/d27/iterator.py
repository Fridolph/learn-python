class MyNumbers: 
    def __iter__(self):
        self.a = 1
        return self

    def __next__(self):
        if self.a <= 5:
            x = self.a
            self.a += 1
            return x 
        else:
            raise StopIteration

my_class = MyNumbers()
myiter = iter(my_class)

for x in myiter:
    print(x)