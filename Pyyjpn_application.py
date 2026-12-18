from rich import print
from rich.panel import Panel

import time
from rich.progress import track

print(Panel("[bold cyan]Child Savings Calculator[/bold cyan]", subtitle="Python on VS Studio"))
print ('Python on VS studio')
print ('============================================')

print ('Child savings calculator')
print ('*******')

#input and varibles 
gross_income = 0

gross_income = int(input('Enter your monthly gross income(Not Net!): '))
name =input('Enter your name: ')

for step in track(range(100), description="[cyan]Calculating savings...[/cyan]"):
    time.sleep(0.03)  # 0.03 seconds x 100 = 3 second loading bar


if gross_income < 5000:
  print("[bold red]Heads up:[/bold red] You earn too little right now.")

elif gross_income < 10000:
  print ('Well You earn decent money, so save up a bit then you can have one')

else:
  print("[bold green]Success![/bold green] You can definitley start thinking about that child.")



print ('       ')

annual_gross_income = 0;
  
annual_gross_income = gross_income * 12; 

print('Your annual gross income without any monthly deductions form expenses will be: ' + str(annual_gross_income)) 


