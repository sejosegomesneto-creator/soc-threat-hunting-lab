log_file = "logs/sample_logs.txt"

patterns = {
    "PowerShell Execution": "powershell",
    "Remote Download": ["curl", "wget"],
    "Reconnaissance": ["whoami", "id", "uname"]
}

def hunt_logs():
    try:
        with open(log_file, "r") as file:
            logs = file.readlines()

        print("[HUNT] Starting threat hunting...\n")

        for line in logs:
            for rule, keywords in patterns.items():
                if isinstance(keywords, list):
                    for keyword in keywords:
                        if keyword in line.lower():
                            print(f"[HUNT ALERT] {rule}: {line.strip()}")
                else:
                    if keywords in line.lower():
                        print(f"[HUNT ALERT] {rule}: {line.strip()}")

    except FileNotFoundError:
        print("Log file not found.")

if __name__ == "__main__":
    hunt_logs()
