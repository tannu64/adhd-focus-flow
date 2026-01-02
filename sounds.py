"""
Sound utility for ADHD-friendly notifications
Uses Windows system sounds - no external dependencies needed
"""
#coded by: Tanveer Hussain
import winsound
import time


def play_start_sound():
    """Phase start - gentle attention grab"""
    winsound.Beep(800, 300)
    time.sleep(0.1)
    winsound.Beep(1000, 300)


def play_warning_sound():
    """5 minute warning - soft reminder"""
    winsound.Beep(600, 200)
    time.sleep(0.05)
    winsound.Beep(600, 200)


def play_complete_sound():
    """Phase complete - satisfying completion tone"""
    winsound.Beep(523, 150)  # C
    time.sleep(0.05)
    winsound.Beep(659, 150)  # E
    time.sleep(0.05)
    winsound.Beep(784, 150)  # G
    time.sleep(0.05)
    winsound.Beep(1047, 300) # High C


def play_break_sound():
    """Break time - relaxing tone"""
    winsound.Beep(400, 400)
    time.sleep(0.1)
    winsound.Beep(350, 500)


def play_urgent_sound():
    """Get attention NOW - for prayer time etc"""
    for _ in range(3):
        winsound.Beep(1000, 150)
        time.sleep(0.1)
        winsound.Beep(1200, 150)
        time.sleep(0.2)


def play_day_complete():
    """Victory sound - day finished!"""
    notes = [523, 587, 659, 698, 784, 880, 988, 1047]
    for note in notes:
        winsound.Beep(note, 100)
        time.sleep(0.05)
    time.sleep(0.2)
    winsound.Beep(1047, 500)


if __name__ == "__main__":
    print("Testing sounds...")
    print("Start sound:")
    play_start_sound()
    time.sleep(1)

    print("Warning sound:")
    play_warning_sound()
    time.sleep(1)

    print("Complete sound:")
    play_complete_sound()
    time.sleep(1)

    print("Break sound:")
    play_break_sound()
    time.sleep(1)

    print("Urgent sound:")
    play_urgent_sound()
    time.sleep(1)

    print("Day complete sound:")
    play_day_complete()