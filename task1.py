# write a progrem to calculate the total bill to be paid of several unit of item after deducting discount and adding tax
'''
items = int (input ("enter the number of item  you want to buy:") )
price = float ( input ( " enter the price of the item "))
discount_rate= 0.10
tax_rate= 0.08 
total_amount= items * price 
discount_amount= discount_rate*total_amount
amount_after_discount=total_amount - discount_amount
tax_amount= tax_rate *  amount_after_discount
actual_amount= amount_after_discount + tax_amount

print(f"the total amount to be paid is {actual_amount}")


'''


items = int (input ("enter the number of item  you want to buy:") )
price = float ( input ( " enter the price of the item "))
discount_rate= 0.10
tax_rate= 0.08 
total_amount= items * price 
discount_amount= discount_rate*total_amount
total_amount -= discount_amount

tax_amount= tax_rate *  total_amount
total_amount +=  tax_amount

print(f"the total amount to be paid is {total_amount}")



