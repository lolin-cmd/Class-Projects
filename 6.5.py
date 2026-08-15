#Programm of custom iterator which prints the factorial of numbers till the limit
#number is reached.
class factorial:
        #constructor
        #intilizing the limit
        def_init_(self, limit):
          self.limit=limit
        #returns an iterator object when called.
        def_iter_(self):
          self.num=1
          self.fact=1
          return self
        #returns the factorial of next number 
        #until the number <=limit.
        def_next_(self):

          #current number.
          curr_num=self.num
          #current number factorial
          curr_fact=self.fact
        
        #if current number <=limit
        if curr_num<=self.lmit:
            
            #updating number for next iteration 
            self.num=self.num+1

            #updating factorial for next iteration
            self.num=self.fact*self.num

            #returning curent number factorial
            return curr_fact
        
        # if number exceeds limit raise error
        else:
            raise Stoplteration

#intialzing the object of the class factorial
fact=factorial(5)
for x in fact:
    print(x)