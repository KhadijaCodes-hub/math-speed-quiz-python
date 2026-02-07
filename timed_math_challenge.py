import random,time

OPERATORS=['+','-','*']
MIN_OPERAND=1
MAX_OPERAND=100

def generate_problems():
    left =random.randint(MIN_OPERAND,MAX_OPERAND)
    right=random.randint(MIN_OPERAND,MAX_OPERAND)
    operator=random.choice(OPERATORS)

    expr=str(left)+operator+str(right)
    answer=eval(expr)
    return expr,answer

NO_OF_PROBLEMS=10
wrong=0
input("Press enter to start!")
print("--------------------")
start_time=time.time()

for i in range(NO_OF_PROBLEMS):
    expr,answer=generate_problems()
    while True:
        guess=input(f"PROBLEM No. {i+1}: {expr} = ")
        if guess==str(answer):
            break
        else:
            wrong+=1
        
end_time=time.time()    
total_time=round(end_time-start_time,2)

print(f"You finished test in {total_time}seconds.")
print("--------------------")