from pyscript import display, document
 
def general_weighted_average(e): 
    first_name = str(document.getElementById("fname").value)
    last_name = str(document.getElementById("lname").value)
    summary = f'Student Name: {first_name} {last_name}'
    units_subject = (5,3,2,1) #This is the units of each subject given in the html code.
    subjects = ['Science', 'Math', 'English', 'Filipino', 'ICT', 'PE'] #list containg all 6 subjects
    english = float(document.getElementById("English").value) #The first subject which is English
    filipino = float(document.getElementById("Filipino").value) #The second subject which is Filipino
    math = float(document.getElementById("Math").value) #The third subject which is Math
    science = float(document.getElementById("Science").value) #The fourth subject which is Science
    pe = float(document.getElementById("PE").value) #    The fifth subject which is PE
    ict = float(document.getElementById("ICT").value) #The sixth subject which is ICT
    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units

    summary = f"""{subjects[0]}: {science:.0f}
{subjects[1]}: {math:.0f}
{subjects[2]}: {english:.0f}
{subjects[3]}: {filipino:.0f}
{subjects[4]}: {ict:.0f}
{subjects[5]}: {pe:.0f}
"""
    

    display(f'Name: {first_name} {last_name}', target="student_info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output')


