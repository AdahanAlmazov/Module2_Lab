

print ("Hello World")


user_name = input("Enter your name: ")
print ("Greetings", user_name)

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number:"))
choose_option = input("Choose options: sum or product: ")
if choose_option == 'sum':
    result = num1 + num2
elif choose_option == 'product':
    result = num1 * num2
else :
    result = "Invalid option"
print("The result is:", result)




#NAME SHEMING
user_height = int(input("Enter your height in cm:    ")) 
user_weight = int(input("Enter your weight in kg: "))
bmi = user_weight / (user_height / 100) ** 2
if bmi < 19:
    print(" Need to go to GYM!")
elif 19 <= bmi < 25:
    print("You are good!")
elif bmi >= 25:
    print("Need diet! You are so fat!")
else :
    print("OMG mo words!")
print("Your BMI is:", round(bmi, 2))

# Purpose	                         Suggested Variable.                      Name	Description
# User’s height input	               user_height	              Stores the height entered by the user (in centimeters or meters).
# User’s weight input	               user_weight	              Stores the weight entered by the user (in kilograms).
# Calculated BMI value	               bmi_result	              Holds the calculated BMI value after computation.



print ("Create an account: ")
db_login = input("Create your login: ")
db_password = input("Create your password: ")

print("\nAccess! Your account created!\n")

print ("------LOGIN to you Account------")
user_login = input("Write your login: ")
user_password = input("Write your password: ")
if user_login == db_login and user_password == db_password:
    login_valid = True
    print ("Access! Welcome: ", user_login)
else :
    login_valid = False
    print("Invalid user Login and Password! Please try again...")

print("\nAuthentication result:", login_valid)



# Purpose	                                    Suggested Variable                            Name	Description
# User-created login	                              db_login	                      Stores the username created by the user.
# User-created password	                              db_password	                  Stores the password created by the user.
# Entered login for login attempt	                  user_login	                  Holds the username input during the login attempt.
# Entered password for login attempt	              user_password	                  Holds the password input during the login attempt.
# Authentication status	                              login_valid	                  Boolean variable that indicates if login was successful (True or False).



morse_dict = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..', ' ': '/'
}

reverse_morse_dict = {v: k for k, v in morse_dict.items()}

english_text = "HELLO WORLD"
morse_code_output = ' '.join(morse_dict[char] for char in english_text)

print("English to Morse:", morse_code_output)

morse_input = morse_code_output
translated_text = ''.join(reverse_morse_dict[code] for code in morse_input.split())

print("Morse to English:", translated_text)

# Purpose	                                                    Suggested Variable                                   Name	Description
# Dictionary mapping English to Morse code	                      morse_dict	                 Stores each English letter and its corresponding Morse code.
# Dictionary mapping Morse code to English	                      reverse_morse_dict	         Reverse lookup table to translate Morse back to English.
# English text input	                                          english_text	                 Stores the English phrase entered by the user.
# Morse code output	                                              morse_code_output	             Holds the Morse code translation of the English input.
# Morse code input	                                              morse_input	                 Stores Morse code entered by the user to translate back to English.
# English translation output	                                  translated_text	             Stores the decoded English message from Morse input.



#Sources in APA format
# W3Schools. (2023). Python tutorial. W3Schools Online Web Tutorials. 
#           https://www.w3schools.com/python/
# GeeksforGeeks. (2022). Python programming language. GeeksforGeeks.  
#           https://www.geeksforgeeks.org/python-programming-language/
# Real Python. (2024). Python tutorials. Real Python. 
#           https://realpython.com/