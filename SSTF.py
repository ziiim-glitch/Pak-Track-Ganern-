from SCAN import calculate_movement


def format_sequence(sequence):
    """Formats a list of cylinder positions as 'a -> b -> c'."""
    return " -> ".join(str(cyl) for cyl in sequence)


def print_sstf_results(initial_head, requests, sequence, final_sequence, movements, total_movement):
    """Formatted output for the SSTF algorithm."""
    print(f"\n==================================================")
    print(f"      RESULT: SHORTEST SEEK TIME FIRST (SSTF)      ")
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
    print(f"Total Head Movement: {total_movement} cylinders\n")


def run_sstf(initial_head, requests):
    """
    SSTF Algorithm.
    Repeatedly services the pending request closest to the current head
    position until every request has been serviced.
    Ties are broken by the lowest cylinder number.
    """
    pending = list(requests)   # copy so the caller's list is untouched
    sequence = []
    current = initial_head

    while pending:
        # Smallest distance first; on a tie, the lowest cylinder number wins
        closest = min(pending, key=lambda x: (abs(x - current), x))
        sequence.append(closest)
        pending.remove(closest)   # removes only ONE copy, so duplicates stay individual
        current = closest

    final_sequence = [initial_head] + sequence

    if sequence:
        movements, total_movement = calculate_movement(sequence, initial_head)
    else:
        movements, total_movement = [], 0   # empty queue: nothing to move

    print_sstf_results(initial_head, requests, sequence, final_sequence, movements, total_movement)

    return sequence, total_movement
