import subprocess
import os

def run_automation():
    # Configuration Management: Get a 'target' from Linux environment or use default
    target = os.getenv("TEST_TARGET", "Default_System")
    print(f"--- Starting Automation for: {target} ---")

    # The Automation Task: Calling the Java Engine
    # This demonstrates cross-language integration
    result = subprocess.run(['java', 'Engine', target], capture_output=True, text=True)
    
    if result.stdout.strip() == "true":
        print("Result: Success - Java Engine verified the input.")
    else:
        print("Result: Failed - Validation error.")

if __name__ == "__main__":
    run_automation()