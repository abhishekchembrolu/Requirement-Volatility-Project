def movie_ticket(tickets,price):
    total_amnt=tickets*price
    if total_amnt>2000:
        return 'coke + popcorn'
    if total_amnt>1500:
        return 'coke'
    else:
        return 'thank you'
tickets=int(input("enter no.of tickets:"))
price=int(input("enter price of tickets:"))
print(movie_ticket(tickets,price))