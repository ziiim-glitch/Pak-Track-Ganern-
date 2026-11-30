def format_sequence(sequence):
    """Formats a list of cylinder positions as 'a -> b -> c'."""
    return " -> ".join(str(cyl) for cyl in sequence)


def calculate_movement(sequence, initial_head):
    """Helper function to calculate movement per step and total head movement."""
    total_movement = 0
    current = initial_head
    movements = []
    
    for req in sequence:
        movement = abs(req - current)
        movements.append((current, req, movement))
        total_movement += movement
        current = req
        
    return movements, total_movement


def print_scan_results(initial_head, requests, sequence, final_sequence, movements, total_movement, direction):
    """Formatted output for SCAN algorithm."""
    print(f"\n==================================================")
    print(f"    RESULT: SCAN (ELEVATOR) - Moving {direction.capitalize()}   ")
    print(f"==================================================")
    print(f"Initial Head Position : {initial_head}")
    print(f"Original Request Queue: {requests}")
    print(f"Service Sequence      : {sequence}")
    print(f"Final Sequence        : {format_sequence(final_sequence)}")
    print("\nMovement Breakdown:")
    print(f"{'From':<10} {'To':<10} {'Movement (Cylinders)'}")
    print("-" * 40)
    for curr, nxt, mov in movements:
        print(f"{curr:<10} {nxt:<10} {mov}")
    print("-" * 40)
    print(f"Total Head Movement   : {total_movement} cylinders\n")


def run_scan(initial_head, requests, disk_min=0, disk_max=199, direction=None):
    """Main SCAN algorithm logic with strict boundary handling."""
    
    if direction is None:
        print("\n--- SCAN (Elevator) Configuration ---")
        print(f"Disk Range: {disk_min} to {disk_max}")
        print("Select initial head direction:")
        print("[1] Right / High (towards Maximum Cylinder)")
        print("[2] Left / Low (towards Minimum Cylinder)")
        
        dir_choice = input("Enter direction choice (1 or 2, default is 1): ").strip()
        direction = "right" if dir_choice != '2' else "left"
    
    # Sort requests
    sorted_reqs = sorted(requests)
    sequence = []
    
    left = [r for r in sorted_reqs if r < initial_head]
    right = [r for r in sorted_reqs if r >= initial_head]
    
    if direction == "right":
        sequence.extend(right)
        # Reach the disk boundary before reversing, per project instructions
        if disk_max not in sequence and (not right or right[-1] != disk_max):
            sequence.append(disk_max)
        sequence.extend(sorted(left, reverse=True))
    else:
        sequence.extend(sorted(left, reverse=True))
        if disk_min not in sequence and (not left or left[0] != disk_min):
            sequence.append(disk_min)
        sequence.extend(right)
        
    final_sequence = [initial_head] + sequence
    movements, total_movement = calculate_movement(sequence, initial_head)
    print_scan_results(initial_head, requests, sequence, final_sequence, movements, total_movement, direction)

    return sequence, movements, total_movement, direction
