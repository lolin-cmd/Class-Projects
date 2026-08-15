class revrange:
    
    def_init_(self, n):
        self.n=next
        self.i=next
    
    def_iter_(self):
        return self

    def_next_(self):
        if self.i==self.n:
            self.n=self.n-1
            return self.i
        else:
            raise Stoplteration
    for temp in revrange(5)
        print(temp)