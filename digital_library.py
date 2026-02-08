import books
#online library
# Library 
# user, book, shelf

# Application requirement
# register, login
# user should be able to register using username, email, passowrd
# login with username, password 

# 
application_name = "Ash's Digital Library"
full_name = "Ashish Ravath"
email = "ashishravth@gmail.com"
username = "Ashish"
password = "ashish123"
wallet_balance = 5000.00
is_logged_in = False

books.print_bookInfo()

# Dictionrie is ',' separated key: value pairs
# key should be a string followed variable naming conventions, values can be any data type
user_details = {
    application_name : "Ash's Digital Library",
    full_name : "Ashish Ravath",
    email : "ashishravth@gmail.com",
    username : "Ashish",
    password : "ashish123",
    wallet_balance : 5000.00,
    is_logged_in : False,
}

# book_info = {
#   name: "",
#   author: "",
#   category: "",
#   genre: "",
#   publishedBy: "",
#   publishedOn: "",
#   price: "",
#   currency: "",
#   shelf: 1 
# }

# shelf_info = {
#   books_in_shelf: {}
# }
#list of books in the library, not adding search by category option for simplicity and to avoid complications for now.

book1_title = "Python Basics for dummies"
book1_price = 300.00
book1_category = "Programming"

book2_title = "programming in C++"
book2_price = 400.00
book2_category = "Programming"

book3_title = "wings of fire"
book3_price = 200.00
book3_category = "Biography"

book4_title = "The laws of human nature"
book4_price = 350.00
book4_category = "Psychology"

book5_title = "Atomic Habits"
book5_price = 250.00
book5_category = "Self-help"

book6_title = "sapiens: a brief history of humankind"
book6_price = 450.00
book6_category = "History"

book7_title = "The lord of the rings"
book7_price = 500.00
book7_category = "Fiction"

#cart to store the books added by the user for purchase
cart = []
purchased_books = []

#welcome message

print ("welcome to" + application_name)
print ("Register or login to start\n")

#Registration
print ("====Register====")
full_name = input("full name: ")
email = input("Email: ")
username = input("username: ")
password = input("Password: ")

print ("\nRegistration Successful! Now you can login.\n")

#simple login after registration
print ("====Login====")
login_username = input("Username: ")
login_username = login_username.strip()
login_password = input("Password: ")
login_password = login_password.strip()

print("username length:", len(username))
print("password:", len(password))
if (login_username == username and login_password == password):
  is_logged_in = True
  print ("Login sucessful! Welcome " + full_name)
else:
  print("Wrong Username or Password. Try again.")

#show wallet and add money
print("\nYour wallet Balance:" + str(wallet_balance))
add_amount = float(input("Add money to wallet "))
wallet_balance = wallet_balance + add_amount
print("New wallet balance: " + str(wallet_balance) +"\n")

#showing books that are available on application
print("\nAvailable Books:\n")
print (f"1. {book1_title} ({book1_category}) : Rs.{book1_price}")
print (f"2. {book2_title} ({book2_category}) : Rs.{book2_price}")
print (f"3. {book3_title} ({book3_category}) : Rs.{book3_price}")
print (f"4. {book4_title} ({book4_category}) : Rs.{book4_price}")
print (f"5. {book5_title} ({book5_category}) : Rs.{book5_price}")
print (f"6. {book6_title} ({book6_category}) : Rs.{book6_price}")
print (f"7. {book7_title} ({book7_category}) : Rs.{book7_price}")

#Buy or rent option 
book_choice = input("\nEnter book number to buy/rent (1-7): ")
rent_or_buy = input("Rent or Buy? (rent/buy): ")
if book_choice =="1":
   selelcted_title = book1_title
   selected_price = book1_price

elif book_choice =="2":
   selelcted_title = book2_title
   selected_price = book2_price
   
elif book_choice =="3":
   selelcted_title = book3_title
   selected_price = book3_price
   
elif book_choice =="4":
   selelcted_title = book4_title
   selected_price = book4_price
   
elif book_choice =="5":
   selelcted_title = book5_title
   selected_price = book5_price

elif book_choice =="6":
   selelcted_title = book6_title
   selected_price = book6_price

elif book_choice =="7":
   selelcted_title = book7_title
   selected_price = book7_price
   
else:
   print ("Invalid book number.")

if rent_or_buy == "rent":
   rent_price = selected_price * 0.30    #Rental Price is 30% of original price
   print("Rental Price ( 30% of Rs." + str(selected_price) + "): Rs." + str(rent_price))
   final_price = rent_price

elif rent_or_buy == "buy":
   print("Buy price: Rs." + str(selected_price))
   final_price = selected_price
else:
   print("Invalid choice. Please Choose rent or buy.")

if wallet_balance >= final_price:
   confirm = input("confirm " + rent_or_buy + "?(Yes/No): ")
   if confirm == "Yes":
      wallet_balance = wallet_balance - final_price
      purchased_books.append(selelcted_title + " ("+rent_or_buy + ")")
      print ("\nSuccess! " + rent_or_buy.capitalize() + " completed.")
      print("Book: " + selelcted_title)
      print("Paid: Rs." + str(final_price))
      print("Remaining balance Rs." + str(wallet_balance))
   else:
      print("Cancelled.")
else:
   print("Not Enough Balance in Wallet.")
   