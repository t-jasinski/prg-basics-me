import queue

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}" # brackets ok
expression2 = "[(2+3]/4)"                 # brackets not correct
expression3 = "(2-3*4+(5/6)"              # brackets not correct

def brackets_ok(expression):
   brackets = queue.LifoQueue()
   for char in expression:
      if char in ('([{'):
         brackets.put(char)
      elif char in(')]}'):
         if brackets.empty():
            return False
         brackets.get()
   return brackets.empty()

if brackets_ok(expression1):
   print("brackets ok")
else:
   print("brackets not ok")

if brackets_ok(expression2):
   print("brackets ok")
else:
   print("brackets not ok")


if brackets_ok(expression3):
   print("brackets ok")
else:
   print("brackets not ok")

