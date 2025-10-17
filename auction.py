import os
def find_winner(bidder_details):
      highest_bid=0
      winner=""
      for bidder in bidder_details:
          bidder_price=bidder_details[bidder]
          if bidder_price>highest_bid:
             highest_bid=bidder_price
             winner=bidder
      print(f"the winner is {winner} with bid price of {highest_bid}")


winner=False
data={}
while not winner:
   name=input("Enter the name: ")
   price=int(input("Enter the bid:"))
   data[name]=price
   more_bidders=input("Are there more bidders: ").lower()
   if more_bidders=='no':
       winner=True
       find_winner(data)
   elif more_bidders=="yes":
        os.system('cls')
