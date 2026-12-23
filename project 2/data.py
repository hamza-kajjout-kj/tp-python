
T = []

with open("text.txt", "r", encoding="utf-8") as f:
    for line in f :
        line = line.strip()               # strip()  remove espace and \n
        if line == "":                    #  or if not line    min katal9a str khawi kadoooz lstr tani   
            continue

        parts = line.split(",")           # it split the line according to the , separator into a list of 6 elements
        if len(parts) == 6:
            ticket = {
                "ticket_id": parts[0].strip(),
                "user_name": parts[1].strip(),
                "subject": parts[2].strip(),
                "category": parts[3].strip(),
                "priority": parts[4].strip().lower(),
                "status": parts[5].strip().lower(),
            }
            T.append(ticket)


def save_tickets():
    with open("text.txt", "w", encoding="utf-8") as f:
        for ticket in T:
            line = (
                ticket["ticket_id"] + ","
                + ticket["user_name"] + ","
                + ticket["subject"] + ","
                + ticket["category"] + ","
                + ticket["priority"] + ","
                + ticket["status"] + "\n"
            )
            f.write(line)