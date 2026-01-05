from pyscript import document

def find_avgrade(event=None): #here to line 7 is how the gen average is calculated add s1 and s2 then divide by 2 
    s1 = float(document.getElementById("score1").value or 0)
    s2 = float(document.getElementById("score2").value or 0)

    avg = (s1 + s2) / 2

    if avg >= 75: #self explanatory if average is greater than or equal to 75 then its passing if not then its failing the avg:.2f makes it only 2 decimals
        message = f"Average: {avg:.2f} Passed"
    else:
        message = f"Average: {avg:.2f} Failed" 
    
    document.getElementById("result").innerText = message
