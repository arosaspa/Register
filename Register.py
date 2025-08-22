# Personal info 
 
message = "This is the small API for register customer" 

print(message) 

#Intro data of the Customer
input_data1 = input("Please enter your Full Name: \n") 
input_data1 = input_data1.strip()

input_data2 = input("Please enter your Email: ") 
input_data2 = input_data2.strip()

input_data3 = input("Please enter your Phone Number: ") 
input_data3 = input_data3.strip() 


#print data 
print(f"\nThank you {input_data1}, we have received your information.") 

print(f"Your Email is: {input_data2}") 

print(f"Your number of Phone is: {input_data3}") 

print("\nWe are processing your registration and send the email " )

print("\n  ***Your registration is complete. Welcome!***")
