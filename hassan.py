import time
import sys
import os

def display_logo():
    logo = """
    ██╗  ██╗ █████╗ ███████╗███████╗ █████╗ ███╗   ██╗
    ██║  ██║██╔══██╗██╔════╝██╔════╝██╔══██╗████╗  ██║
    ███████║███████║███████╗█████╗  ███████║██╔██╗ ██║
    ██╔══██║██╔══██║╚════██║██╔══╝  ██╔══██║██║╚██╗██║
    ██║  ██║██║  ██║███████║███████╗██║  ██║██║ ╚████║
    ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═══╝
                🔥 Hassan Brand Tool 🔥
    """
    print(logo)

def mobile_rest():
    print("\n📱 Welcome to Hassan's Mobile Rest Script!")
    print("😴 Your mobile is now entering rest mode...")
    print("⚠ Please do not use your device during this time.\n")
    
    # Set rest duration in seconds (default: 5 minutes = 300 seconds)
    rest_duration = 300
    start_time = time.time()
    
    try:
        while True:
            elapsed = time.time() - start_time
            remaining = max(0, rest_duration - elapsed)
            
            if remaining <= 0:
                break
                
            mins, secs = divmod(remaining, 60)
            timer = '{:02d}:{:02d}'.format(int(mins), int(secs))
            sys.stdout.write(f"\r⏳ Rest time remaining: {timer}")
            sys.stdout.flush()
            time.sleep(1)
            
        print("\n\n✅ Rest period complete! Your mobile is now refreshed. 🚀")
        
    except KeyboardInterrupt:
        print("\n\n⚠ Rest period interrupted. Your mobile is only partially rested.")

if __name__ == "__main__":
    display_logo()
    input("👉 Press Enter to show my All convo tool panel or Ctrl+C to exit...")
    mobile_rest()