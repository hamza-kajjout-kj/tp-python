# {}       []

from data import T


# --------------------------
# -------- add ticket ------
# --------------------------

VALID_PRIORITIES = ["faible", "moyenne", "élevée"]
VALID_STATUSES = ["ouvert", "en cours", "résolu"]


def add_ticket(ticket) :
    for i in T:
        if i["ticket_id"] == ticket:
            print("---------- ticket execte ----------")
            return
        

    priority = ticket["priority"].strip().lower()
    status = ticket.get("status", "ouvert").strip().lower()     

    if priority not in VALID_PRIORITIES:
        print("--- Error priority not find ---")
        return False
    
    if status not in VALID_STATUSES:
        print("--- Error status not find ---")
        return 
    
    T.append({
        "ticket_id" : ticket["ticket_id"] ,
        "user_name" : ticket["user_name"]  ,
        "subject " : ticket["subject"] ,
        "category": ticket["category"]  ,
        "priority ": ticket["priority"] ,
        "status ": ticket["status"] })
    print("--- add succesfuly ---")

# --------------------------
# -------- delete ticket ------
# --------------------------


def delete_ticket(ticket):
    target = str(ticket).strip()
    for i in T:
        if str(i.get("ticket_id", "")).strip() == target:
            T.remove(i)
            print("--- ticket removed ---")
            return 
    print("--- ticket not found ---")
    
# --------------------------
# -------- updete ticket ---
# --------------------------
# {}       []

        
def update_ticket_status(ticket_id, status):
    target = str(ticket_id).strip()
    new_status = status.strip().lower()

    if new_status not in VALID_STATUSES:
        print("Error: invalid status.")
        return False

    for i in T:
        if i["ticket_id"] == target:
            i["status"] = new_status
            print("---- Status updated. ----")
            return True
    print(" ---- Ticket not found. ----")
    return False
            
        

