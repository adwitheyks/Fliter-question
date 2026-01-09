ages = [12, 25, 17, 30, 16, 22]

eligible_voters  = list(filter(lambda x:x >= 18 , ages))

print(eligible_voters)
