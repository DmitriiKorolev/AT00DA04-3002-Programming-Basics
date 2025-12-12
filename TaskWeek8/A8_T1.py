import time
def main():
    pause_duration=None
    print("Program starting.")

    while True:
        print("Options:")
        print("1 - Set pause duration")
        print("2 - Activate pause")
        print("0 - Exit")
        
        try:
            choice=int(input("Your choice: "))
            if choice==0:
                print("Exiting program.")
                print()

                break
            elif choice==1:
                user_pause_duration=float(input("Insert pause duration (s):"))
                pause_duration=user_pause_duration
                print()
            elif choice==2:
                if pause_duration is not None:
                    print(f"Pausing for {pause_duration} seconds.")
                    time.sleep(pause_duration)
                    print("Unpaused.")
                    print()
                else:
                    print("Pause is not set.")
                    print("Set pause first.")
            else:
                print("Unknown option!")
        except ValueError:
            print("Unknown option!")
    print("Program ending.")
if __name__ == "__main__":
    main()
