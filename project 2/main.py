from management import add_ticket, delete_ticket, update_ticket_status
from data import save_tickets
from display import (
    display_high_priority_tickets,
    display_tickets,
    display_top_category,
    search_ticket,
)

def display_menu() :
    print("\n== LIBRARY MANAGEMENT MENU ==")
    print(" ------1. Créer un ticket ------------------------------- ")
    print(" ------2. Supprimer un ticket --------------------------- ")
    print(" ------3. Rechercher un ticket -------------------------- ")
    print(" ------4. Afficher les tickets prioritaires ------------- ")
    print(" ------5. Afficher tous les tickets --------------------- ")
    print(" ------6. Modifier le statut d’un ticket ---------------- ")
    print(" ------7. Afficher la catégorie la plus fréquente ------- ")
    print("-------0. Quitter ----------------------------------------")



def main():
    while True:
        display_menu()
        choice = input("Choix : ").strip()

        if choice == "1":
            ticket = {
                "ticket_id": input("ticket_id: "),
                "user_name": input("user_name: "),
                "subject":  input("subject: "),
                "category": input("category: "),
                "priority": input("priority (faible/moyenne/élevée): "),
                "status":   input("status (ouvert/en cours/résolu):")
            }
            add_ticket(ticket)
        elif choice == "2":
            delete_ticket(input("ticket_id to delete: "))
        elif choice == "3":
            search_ticket(input("ticket_id to search: "))
        elif choice == "4":
            display_high_priority_tickets()
        elif choice == "5":
            display_tickets()
        elif choice == "6":
            tid = input("ticket_id: ")
            status = input("new status (ouvert/en cours/résolu): ")
            update_ticket_status(tid, status)
        elif choice == "7":
            display_top_category()
        elif choice == "0":
            save_tickets()
            print(" Bye! ")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
    
