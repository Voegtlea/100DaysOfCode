#dictionary 
"""
prog_dict = {"potato": "salad","onion":"soup","jesus": "fucking Christ"}

print(prog_dict["jesus"])

prog_dict["apple"]="pie"

empty_dict = {}

print(prog_dict)
print(empty_dict)

# to wipe a dictionary
#prog_dict = {}

#to replace item
prog_dict["apple"] = "cake"

for thing in prog_dict:#will print the key value
    print(thing)
    print(prog_dict[thing])

#guess what butter cup, you can nest lists inside a dictionary

listed_dict = {"potato salad": ["potato", "mayo", "salt", "pepper", "salad"],"onion soup":["onions", "butter", "no corn", " and soup"]}

#to reference it treat it like a 2d array
print(listed_dict["potato salad"][2])
print(listed_dict["onion soup"][0])

#new fun and exciting information just dropped bucko, you can make a dictionary of dictionaries

dicted_dict = {
    "North America":{"USA": "Washington DC", "Canada": "idk, Ontario", "Mexico": "Mexico City"},
    "Central America":{"Paraguay": "probably should have looked this up", "Honduras": "I knew this back in high school"},
    "South America":{"Brazil": "RIO", "Chile": "Papadopalous"}}

print(dicted_dict)
print(dicted_dict["North America"])
print(dicted_dict["North America"]["USA"])

dicted_dict["Europe"] = {"England": "london", "Ireland": "Kathy"}

print(dicted_dict)

dicted_dict["Africa"] = {"Uganda":["tree", "River", "mountain"]}

print(dicted_dict)
print(dicted_dict["Africa"])
print(dicted_dict["Africa"]["Uganda"][1])
"""

auction_on = True
bidder = ""
bidder_bid = 0
bid_table = {}
bid_comparason = 0
bid_winner = ""

while auction_on:
    bidder = input("What is your name: ")
    bidder_bid = int(input("what is your bid: "))

    bid_table[bidder] = bidder_bid

    continue_auction = input("are there any more bids: press \'y\' or \'n\'")

    if continue_auction == "n":
        auction_on = False
    else:
        auction_on = True

for bids in bid_table:
    if bid_table[bids] > bid_comparason:
        bid_winner = bids
        bid_comparason = bid_table[bids]

print(f"the winner is {bid_winner}, with a bid of {bid_comparason}")
