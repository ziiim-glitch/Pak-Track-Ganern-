from scan import calculate_movement

def print_sstf_results(initial_head, requests, sequence, movements, total_movement):
    """Formatted output for the first half of the SSTF algorithm."""
    print(f"\n==================================================")
    print(f"    RESULT: SHORTEST SEEK TIME FIRST (SSTF - PART 1) ")
    print(f"==================================================")
    print(f"Initial Head Position : {initial_head}")
    print(f"Original Request Queue: {requests}")
    print(f"Service Sequence (Partial): {sequence}")
    print("\nMovement Breakdown:")
    print(f"{'From':<10} {'To':<10} {'Movement (Cylinders)'}")
    print("-" * 40)
    for curr, nxt, mov in movements:
        print(f"{curr:<10} {nxt:<10} {mov}")
    print("-" * 40)
    print(f"Partial Total Movement: {total_movement} cylinders\n")

def run_sstf_first_half(initial_head, requests):
    """
    SSTF Algorithm - First Half Implementation.
    Processes the closest requests iteratively for the first half of the queue,
    leaving the remaining half for your groupmate's module.
    """
    pending = list(requests)
    sequence = []
    current = initial_head
    
    # Calculate how many requests belong to the first half
    half_limit = (len(pending) + 1) // 2
    
    # Process only the first half of the pending requests
    while pending and len(sequence) < half_limit:
        # Find the request closest to the current head position
        closest = min(pending, key=lambda x: abs(x - current))
        sequence.append(closest)
        pending.remove(closest)
        current = closest
        
    movements, total_movement = calculate_movement(sequence, initial_head)
    print_sstf_results(initial_head, requests, sequence, movements, total_movement)
    
    # Return remaining pending requests and current head for your groupmate's part
    return current, pending
