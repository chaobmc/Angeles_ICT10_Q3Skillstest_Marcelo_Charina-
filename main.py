from pyscript import document
from pyscript import window

def checkPassword(event=None):

    pASsword = document.getElementById("pASsword").value

    hasLetter = False
    hasNumber = False

    for char in pASsword:
        if char.isalpha():
            hasLetter = True
        if char.isdigit():
            hasNumber = True

    if len(pASsword) < 10:
        document.getElementById("result").innerHTML = "Password must be at least 10 characters long." "<img src='goofy.PNG' width='150'>"

    elif not hasLetter:
        document.getElementById("result").innerHTML = "Password must contain at least one letter."  "<img src='goofy.PNG' width='150'>"

    elif not hasNumber:
        document.getElementById("result").innerHTML = "Password must contain at least one number."  "<img src='goofy.PNG' width='150'>"

    else:
        document.getElementById("result").innerHTML = "Account successfully created!"


window.checkPassword = checkPassword