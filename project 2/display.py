from data import T

# {}       []

# --------------------------
# -------- search ticket ---
# --------------------------

def print_ticket(i):
    print(
        f"{i['ticket_id']} ,{i['user_name']} , {i['subject']} , "
        f"{i['category']} , priority = {i['priority']} , status = {i['status']}"
        )
    
def search_ticket(ticket_id) :
    target = str(ticket_id).strip()     # convert int to srt and remove espace
    for i in T: 
        if i["ticket_id"] == target:
            print_ticket(i)
            return
    print("---- ticket not found ----")
    return
# --------------------------
# -------- hight ticket ----
# --------------------------

def display_high_priority_tickets() :
    found = False                            #  we begin by false (there is no hight priority ticket yet)
    for i in T:
        if i["priority"] == "élevée":
            print_ticket(i)
            found = True            
    if not found:                     #  if found reste false  (no hight priority)
        print("---- mo night priority ----")
        
                
# --------------------------
# -------- display ticket ---
# --------------------------

def display_tickets() :
    for i in T:
        print_ticket(i)                        # l'appel 
        
        if i == "" :                           # or len(T) == 0         
            print("---- There is No ticket ----")

# --------------------------
# -------- display ticket ---
# --------------------------

def display_top_category():
    if len(T) == 0:
        print("---- No ticket ----")
        
    counts = {}
    for i in T:
        y = i["category"]
        if y  in counts:
            counts[y]  += 1
    else: 
        counts[y] = 1
            
    best_i = ""
    best_count = 0
    for i, count in counts.items():
        if count > best_count:
            best_count = count
            best_i = i

    print(f"Top category: {best_i} ({best_count})")
            
            