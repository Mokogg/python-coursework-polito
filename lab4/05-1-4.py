total_tickets = 100
max_tickets_per_client = 4
byuer_amount = 0

while total_tickets > 0:

    byuer_amount += 1

    request_ticket = int(input("Provide amount of tickets u want to buy(no more that 4 tickets): "))

    if request_ticket < 0:
        print("U can't provide negative number")

    if request_ticket > total_tickets:
        print("You can't buy more tickets that we have")

    elif request_ticket > max_tickets_per_client:
        print("You can buy no more that 4 tickets")

    else:
        total_tickets = total_tickets - request_ticket
        print("Your order for", request_ticket, "have been prossed succsesfully", "Total ammount tickets left:", total_tickets)
        print("The total number of buyers:", byuer_amount)