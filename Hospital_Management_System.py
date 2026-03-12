from collections import deque

# ---------------------------
# Patient Node for Linked List
# ---------------------------
class Patient:
    def __init__(self, pid, name, age, priority):
        self.pid = pid
        self.name = name
        self.age = age
        self.priority = priority
        self.next = None


# ---------------------------
# Linked List for Patient Records
# ---------------------------
class PatientLinkedList:
    def __init__(self):
        self.head = None

    # Add patient
    def add_patient(self, pid, name, age, priority):
        new_patient = Patient(pid, name, age, priority)

        if self.head is None:
            self.head = new_patient
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_patient

    # Display patients
    def display_patients(self):
        if self.head is None:
            print("No patient records found.")
            return

        temp = self.head
        print("\nPatient Records:")
        while temp:
            print(f"ID: {temp.pid} | Name: {temp.name} | Age: {temp.age} | Priority: {temp.priority}")
            temp = temp.next

    # Search patient by ID
    def search_patient(self, pid):
        temp = self.head
        while temp:
            if temp.pid == pid:
                print("\nPatient Found:")
                print(f"ID: {temp.pid} | Name: {temp.name} | Age: {temp.age} | Priority: {temp.priority}")
                return
            temp = temp.next

        print("Patient not found.")

    # Sort patients by priority
    def sort_by_priority(self):
        if self.head is None:
            print("No patient records to sort.")
            return

        swapped = True
        while swapped:
            swapped = False
            temp = self.head

            while temp.next:
                if temp.priority > temp.next.priority:
                    temp.pid, temp.next.pid = temp.next.pid, temp.pid
                    temp.name, temp.next.name = temp.next.name, temp.name
                    temp.age, temp.next.age = temp.next.age, temp.age
                    temp.priority, temp.next.priority = temp.next.priority, temp.priority
                    swapped = True
                temp = temp.next

        print("\nPatients sorted by priority:")
        self.display_patients()


# ---------------------------
# Queue for Waiting List
# ---------------------------
class WaitingQueue:
    def __init__(self):
        self.queue = deque()

    def add_to_queue(self, name):
        self.queue.append(name)
        print(name, "added to waiting queue.")

    def serve_patient(self):
        if len(self.queue) == 0:
            print("No patients in queue.")
        else:
            print(self.queue.popleft(), "is being served.")

    def display_queue(self):
        if len(self.queue) == 0:
            print("Queue is empty.")
        else:
            print("Waiting Queue:", list(self.queue))


# ---------------------------
# Main Menu
# ---------------------------
patient_list = PatientLinkedList()
waiting_queue = WaitingQueue()

while True:
    print("\n===== Hospital Patient Management System =====")
    print("1. Add Patients")
    print("2. Display Patients")
    print("3. Search Patient by ID")
    print("4. Sort Patients by Priority")
    print("5. Add Patient to Waiting Queue")
    print("6. Serve Patient from Queue")
    print("7. Display Waiting Queue")
    print("8. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        n = int(input("Enter number of patients to add: "))

        for i in range(n):
            print(f"\nEnter details for Patient {i+1}")
            pid = int(input("Enter Patient ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            priority = int(input("Enter Priority (1=High, 2=Medium, 3=Low): "))

            patient_list.add_patient(pid, name, age, priority)

        print(n, "patients added successfully.")

    elif choice == 2:
        patient_list.display_patients()

    elif choice == 3:
        pid = int(input("Enter Patient ID to search: "))
        patient_list.search_patient(pid)

    elif choice == 4:
        patient_list.sort_by_priority()

    elif choice == 5:
        name = input("Enter patient name for queue: ")
        waiting_queue.add_to_queue(name)

    elif choice == 6:
        waiting_queue.serve_patient()

    elif choice == 7:
        waiting_queue.display_queue()

    elif choice == 8:
        print("Exiting program.")
        break

    else:
        print("Invalid choice!")