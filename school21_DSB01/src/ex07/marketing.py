import sys


def call_center(clients, recipients):
    not_recipients = list(set(clients) - set(recipients))
    print(not_recipients)

def potential_clients(participants, clients):
    not_clients = list(set(participants) - set(clients))
    print(not_clients)
def loyalty_program(clients, participants):
    not_participants = list(set(clients) - set(participants))
    print(not_participants)



def main():
    clients = ['andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
    'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
    'elon@paypal.com', 'jessica@gmail.com']
    participants = ['walter@heisenberg.com', 'vasily@mail.ru',
    'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
    'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com']
    recipients = ['andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is']

    if len(sys.argv) != 2:
        raise Exception("Expected one argument")
    
    task_name = sys.argv[1]
    
    if task_name == 'call_center':
        call_center(clients, recipients)
    elif task_name == 'potential_clients':
        potential_clients(participants, clients)
    elif task_name == 'loyalty_program':
        loyalty_program(clients, participants)
    else:
        raise Exception("Unknown task name")

if __name__ == "__main__":
    main()