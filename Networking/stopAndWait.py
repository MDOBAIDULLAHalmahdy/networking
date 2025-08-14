# run this command first: pip install tabulate
import random
import time
from tabulate import tabulate

def random_chance(probability):
    return random.random() < probability

def stop_and_wait(total_frames=5):
    seq = 0
    frame_sent = 0
    timeline = []  # store events for table

    while frame_sent < total_frames:
        events = [frame_sent + 1, seq, "", "", "", ""]
        events[2] = f"Frame {frame_sent + 1} (Seq={seq}) sent"

        # Simulate frame transmission
        if random_chance(0.2):
            events[3] = "Lost"
            events[5] = "Timeout → Retransmit"
        elif random_chance(0.1):
            events[3] = "Corrupted"
            events[5] = "Timeout → Retransmit"
        else:
            events[3] = "Received OK"
            events[4] = f"ACK {seq} sent"
            # Simulate ACK loss
            if random_chance(0.2):
                events[4] += " (Lost)"
                events[5] = "Timeout → Retransmit"
            else:
                events[5] = f"ACK {seq} received"
                seq = 1 - seq
                frame_sent += 1

        timeline.append(events)
        time.sleep(1)  # simulate waiting time

    # Final success row
    timeline.append(["-", "-", "-", "-", "-", "All frames sent successfully!"])
    print(tabulate(timeline, headers=["Frame No.", "Seq", "Sender Action", "Receiver Action", "ACK Status", "Result"], tablefmt="grid"))

if __name__ == "__main__":
    random.seed()
    stop_and_wait()
