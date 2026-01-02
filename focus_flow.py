"""
ADHD Focus Flow - State-based productivity system
No fixed times - reads current time and flows forward
Sound notifications keep you on track

Run: python focus_flow.py

First install: pip install win10toast
"""

import time
from datetime import datetime, timedelta
import threading
import msvcrt  # Windows keyboard input
from sounds import (
    play_start_sound,
    play_warning_sound,
    play_complete_sound,
    play_break_sound,
    play_urgent_sound,
    play_day_complete
)

# Windows toast notifications
try:
    from win10toast import ToastNotifier
    toaster = ToastNotifier()
    TOAST_AVAILABLE = True
except ImportError:
    TOAST_AVAILABLE = False
    print("Note: pip install win10toast for desktop notifications")


def show_notification(title, message, duration=5):
    """Show Windows toast notification"""
    if TOAST_AVAILABLE:
        try:
            toaster.show_toast(
                title,
                message,
                duration=duration,
                threaded=True
            )
        except:
            pass  # Silently fail if notification fails


# Phase definitions: (name, duration_minutes, phase_type)
# Types: "deep" = deep work, "break" = rest, "low" = low-energy task
PHASES = [
    ("Setup + Green Tea ☕", 15, "break"),
    ("DEEP WORK - Core Task 🔥", 120, "deep"),
    ("Eat Rice 🍚", 20, "break"),
    ("DEEP WORK - Continue 🔥", 60, "deep"),
    ("Jumma Prayer 🕌", 40, "break"),
    ("DEEP WORK - Finalize 🔥", 90, "deep"),
    ("Walk in Park 🌳", 30, "break"),
    ("Bike Wash 🏍️", 60, "low"),
    ("Review & Prep Tomorrow 📝", 90, "deep"),
]


class FocusFlow:
    def __init__(self):
        self.current_phase = 0
        self.phase_start_time = None
        self.paused = False
        self.running = True

    def clear_screen(self):
        print("\033[2J\033[H", end="")

    def get_phase_sound(self, phase_type):
        if phase_type == "deep":
            return play_start_sound
        elif phase_type == "break":
            return play_break_sound
        else:
            return play_start_sound

    def display_status(self, phase_name, phase_type, minutes_left, total_minutes):
        self.clear_screen()
        now = datetime.now().strftime("%H:%M")

        # Progress bar
        progress = (total_minutes - minutes_left) / total_minutes
        bar_width = 40
        filled = int(bar_width * progress)
        bar = "█" * filled + "░" * (bar_width - filled)

        print("=" * 50)
        print(f"  FOCUS FLOW - {now}")
        print("=" * 50)
        print()
        print(f"  Phase {self.current_phase + 1}/{len(PHASES)}")
        print(f"  {phase_name}")
        print()
        print(f"  [{bar}]")
        print(f"  {minutes_left} minutes remaining")
        print()

        if phase_type == "deep":
            print("  💪 DEEP WORK MODE - Phone silent!")
        elif phase_type == "break":
            print("  😌 Rest phase - recharge")
        else:
            print("  🔧 Low-energy task - easy does it")

        print()
        print("-" * 50)
        print("  [SPACE] = Done early  |  [P] = Pause")
        print("  [S] = Skip phase      |  [Q] = Quit")
        print("-" * 50)

    def check_input(self):
        """Non-blocking keyboard check"""
        if msvcrt.kbhit():
            key = msvcrt.getch().decode('utf-8', errors='ignore').lower()
            return key
        return None

    def run_phase(self, phase_idx):
        phase_name, duration_minutes, phase_type = PHASES[phase_idx]
        self.phase_start_time = datetime.now()
        end_time = self.phase_start_time + timedelta(minutes=duration_minutes)

        # Play start sound + notification
        sound_func = self.get_phase_sound(phase_type)
        sound_func()
        show_notification(
            "🎯 Phase Started",
            f"{phase_name}\n{duration_minutes} minutes",
            duration=5
        )

        warning_played = False

        while datetime.now() < end_time and self.running:
            if self.paused:
                time.sleep(0.5)
                continue

            remaining = end_time - datetime.now()
            minutes_left = int(remaining.total_seconds() / 60)

            # 5 minute warning
            if minutes_left == 5 and not warning_played:
                play_warning_sound()
                show_notification(
                    "⚠️ 5 Minutes Left!",
                    f"{phase_name}\nWrap it up!",
                    duration=5
                )
                warning_played = True
                print("\n  ⚠️  5 MINUTES LEFT!")

            self.display_status(phase_name, phase_type, minutes_left, duration_minutes)

            # Check for keyboard input
            key = self.check_input()
            if key == ' ':  # Space = done early
                print("\n  ✓ Phase completed early!")
                play_complete_sound()
                time.sleep(1)
                return "next"
            elif key == 'p':  # Pause
                self.paused = not self.paused
                if self.paused:
                    print("\n  ⏸️  PAUSED - Press P to resume")
                    # Extend end time while paused
                    pause_start = datetime.now()
                    while self.paused:
                        key = self.check_input()
                        if key == 'p':
                            self.paused = False
                            pause_duration = datetime.now() - pause_start
                            end_time += pause_duration
                        time.sleep(0.3)
            elif key == 's':  # Skip
                print("\n  ⏭️  Skipping phase...")
                time.sleep(1)
                return "next"
            elif key == 'q':  # Quit
                return "quit"

            time.sleep(1)

        # Phase complete
        play_complete_sound()
        show_notification(
            "✅ Phase Complete!",
            f"{phase_name}\nGreat job! Next phase coming...",
            duration=5
        )
        print(f"\n  ✅ {phase_name} COMPLETE!")
        time.sleep(2)
        return "next"

    def run(self):
        print("\n" + "=" * 50)
        print("  FOCUS FLOW STARTING")
        print("  " + datetime.now().strftime("%A, %B %d - %H:%M"))
        print("=" * 50)
        print("\n  Get ready! First phase starting in 3 seconds...")
        play_start_sound()
        time.sleep(3)

        while self.current_phase < len(PHASES) and self.running:
            result = self.run_phase(self.current_phase)

            if result == "quit":
                print("\n  Session ended. Progress saved in your memory.")
                print(f"  Completed {self.current_phase} of {len(PHASES)} phases")
                break
            elif result == "next":
                self.current_phase += 1

        if self.current_phase >= len(PHASES):
            self.clear_screen()
            print("\n" + "=" * 50)
            print("  🎉 ALL PHASES COMPLETE! 🎉")
            print("=" * 50)
            print("\n  You did it! Full day completed.")
            print("  Consistency > Motivation")
            print("\n  Go rest. You earned it.")
            play_day_complete()


def main():
    print("\n" + "=" * 50)
    print("  ADHD FOCUS FLOW")
    print("  State-based productivity - no fixed times")
    print("=" * 50)
    print("\n  Today's phases:")

    total_minutes = 0
    for i, (name, duration, ptype) in enumerate(PHASES, 1):
        total_minutes += duration
        hours = duration // 60
        mins = duration % 60
        time_str = f"{hours}h {mins}m" if hours else f"{mins}m"
        print(f"  {i}. {name} ({time_str})")

    total_hours = total_minutes // 60
    total_mins = total_minutes % 60
    print(f"\n  Total focus time: {total_hours}h {total_mins}m")
    print("\n  Press ENTER to start or Q to quit...")

    while True:
        if msvcrt.kbhit():
            key = msvcrt.getch()
            if key == b'\r':  # Enter
                break
            elif key.lower() == b'q':
                print("\n  Maybe next time. Take care!")
                return

    flow = FocusFlow()
    flow.run()


if __name__ == "__main__":
    main()
