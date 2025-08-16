Reset = '\033[0m'
magenta = '\033[35m'

combine = '0'

t_amount = int(input("What was the total bill amount: "))
t_Ptip = input("What is the percentage tip you want to give: ")

Remove = list(t_Ptip)
Symbol = Remove[-1]

if Symbol == "%":
    true_value = Remove[0:-1] 
    for t in true_value:
        combine += t
    t_Ptip = int(combine)
else:
    t_Ptip = int(t_Ptip)
a_tip = t_amount * t_Ptip/100

a_tip = round(a_tip, 2)

print(f'''The total amount due is {magenta} {a_tip} {Reset} dollars.''')
