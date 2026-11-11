
import sys
from scan import run_scan
from fcfs import run_fcfs
from sstf import run_sstf

def main():
    print("==================================================")
    print("        DISK SCHEDULING SIMULATOR (TOPIC 4)       ")
    print("==================================================")
    
    # --- INPUT SECTION WITH LOOP ON ERROR ---
    while True:
        try:
            print("--- Enter Disk Parameters ---")
            disk_min = int(input("Enter Minimum Disk Cylinder: "))
            disk_max = int(input("Enter Maximum Disk Cylinder: "))
            initial_head = int(input("Enter Initial Head Position: "))
            
            req_input = input("Enter Request Queue (comma separated, e.g., 98,183,37,122): ")
            
            # Converting the comma string into a list of integers
            raw_requests = req_input.split(",")
            requests = []
            for r in raw_requests:
                if r.strip() != "":
                    requests.append(int(r.strip()))
                    
        except ValueError:
            print("[ERROR] Invalid input format. Please enter valid integer numbers only. Let's try again.")
            continue
            
        # --- INPUT VALIDATION ---
        if disk_min >= disk_max:
            print("[ERROR] Minimum cylinder cannot be greater than or equal to maximum cylinder. Let's try again.")
            continue
            
        if initial_head < disk_min or initial_head > disk_max:
            print(f"[ERROR] Initial head position ({initial_head}) is out of disk bounds ({disk_min}-{disk_max}). Let's try again.")
            continue
            
        error_found = False
        for req in requests:
            if req < disk_min or req > disk_max:
                print(f"[ERROR] Request ({req}) falls outside the disk boundaries ({disk_min}-{disk_max}). Let's try again.")
                error_found = True
                break
                
        if error_found:
            continue
            
        break

    # --- ALGORITHM SELECTION MENU ---
    while True:
        print("==================================================")
        print("               ALGORITHM SELECTION                ")
        print("==================================================")
        print("[1] First-Come, First-Served (FCFS)")
        print("[2] Shortest Seek Time First (SSTF)")
        print("[3] SCAN (Elevator)")
        print("[4] Run All Algorithms")
        print("[5] Exit Simulator")
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            run_fcfs(initial_head, requests)
        elif choice == '2':
            run_sstf(initial_head, requests)
        elif choice == '3':
            run_scan(initial_head, requests, disk_min, disk_max)
        elif choice == '4':
            print("Simulating all algorithms...\n")
            run_fcfs(initial_head, requests)
            run_sstf(initial_head, requests)
            run_scan(initial_head, requests, disk_min, disk_max)
        elif choice == '5':
            print("Exiting simulator. Thank you!")
            break
        else:
            print("[ERROR] Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
