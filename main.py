from pyscript import document, display
#The function that is triggered by the code when the button is pressed

def general_weighted_average(e):
    # Gather student info from input fields
    first_name = document.getElementById("first_name").value # Get the value of the first name input field
    last_name = document.getElementById("last_name").value

    #converts the input value to a float data type
    science = float(document.getElementById("grade0").value)
    math = float(document.getElementById("grade1").value) 
    english = float(document.getElementById("grade2").value) 
    filipino = float(document.getElementById("grade3").value) 
    ict = float(document.getElementById("grade4").value) 
    pe = float(document.getElementById("grade5").value)

    #calculation for the gwa
    subjects = [Science, Math, English, Filipino, ICT, PE]
    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units

   
    #summary of the grades
    summary = f"""
{subjects[0]}: {science:.0f}
{subjects[1]}: {math:.0f}
{subjects[2]}: {english:.0f}
{subjects[3]}: {filipino:.0f}
{subjects[4]}: {ict:.0f}
{subjects[5]}: {pe:.0f}
"""

 #uses display() function to show the output onto the website
    display(f'Name: {first_name} {last_name}', target="output2")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output1')
    if gwa >= 75:
        display("Congratulations! You passed this semester.", target="output1")
    else:
        display("Unfortunately, you did not pass this semester. Better luck next time!", target="output1")
