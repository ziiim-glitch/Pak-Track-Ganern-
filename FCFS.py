from SCAN import calculate_movement

def print_fcfs_results(initial_head, requests, sequence, movements, total_movement):
    """Formatted output for the FCFS algorithm."""
    print(f"\n==================================================")
    print(f"        RESULT: FIRST-COME, FIRST-SERVED (FCFS)    ")
    print(f"==================================================")
    print(f"Initial Head Position : {initial_head}")
    print(f"Original Request Queue: {requests}")
    print(f"Service Sequence      : {sequence}")
    print("\nMovement Breakdown:")
    print(f"{'From':<10} {'To':<10} {'Movement (Cylinders)'}")
    print("-" * 40)
    for curr, nxt, mov in movements:
        print(f"{curr:<10} {nxt:<10} {mov}")
    print("-" * 40)
    print(f"Total Head Movement: {total_movement} cylinders\n")

def run_fcfs(initial_head, requests):
    """
    FCFS Algorithm.
    Services requests strictly in their original input order.
    No sorting, no skipping; duplicates are kept.
    """
    sequence = list(requests)   # same order as the input

    if sequence:
        movements, total_movement = calculate_movement(sequence, initial_head)
    else:
        movements, total_movement = [], 0

    print_fcfs_results(initial_head, requests, sequence, movements, total_movement)

    return sequence, total_movement
