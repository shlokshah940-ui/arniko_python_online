#1 write the single line code using and and not that seat a variable book_flight to true  if (flight_cost is under the MAX_PRICE )AND (the destination is not "Asia")
#Output :print the final boolean value of book_flight



"""flight_cost=500
Max_price=700
destination="Europ"

book_flight=(flight_cost < Max_price) and (destination !="Asia")
print(book_flight)"""






2# write two seprate print statement:
# use the in operater to check if employee_id in approved_ids
#use the not in operator to check if "Z999" is not in approved_ids
#approved_ids=["A101","B205","C303","D410"]
#employee_id=input ("Enter the employee_id")
#balance=1000.00
#deposit=250.00
#service_fee=10.50
#interest_rate=1.05 (5% growth)


 # soln
 
"""approved_ids=["A101","B205","C303","D410"]
employee_id=input("enter employee_id:")
print(employee_id in approved_ids)
print("Z999" not in approved_ids)"""





# 3 Question : perform the following operation using assignment operators:
#apply the deposite using the +=operator.
#subtract the service_fee using the -=operator
#apply the interest_rate multiplier (for growth) using the *=operator
#  initalization a new variable , share , with the final balance. then, use the //= operater on shares to determine how many full$100 unit 
#shares can be purchased from that amount .
# Output : print balance after step 1,2,3 and the fainal integer value of shares after step 4





balance=1000.00
deposit=250.00
service_fee=10.50
interest_rate=1.05  #5% growth

balance += deposit #step 1
balance -= service_fee #step 2
balance *= interest_rate #step 3

shares = balance
shares //= 100  #step 4
print("Balance after step1 , step 2, step 3:", balance )            
print("final shares after step 4:",int (shares))


