import subprocess
import os

def run_livekit_server():
    """
    Այս ֆունկցիան օգնում է գործարկել LiveKit սերվերը տեղային միջավայրում (Self-hosted):
    Ըստ առաջադրանքի պահանջի, մենք չենք օգտագործում LiveKit Cloud:
    """
    
    command = ["livekit-server", "--dev", "--bind", "0.0.0.0"]

    print("Գործարկվում է LiveKit Open Source սերվերը...")
    print("URL: ws://localhost:7880")
    print("API Key: devkey")
    print("API Secret: secret")

    try:
        subprocess.run(command, check=True)
    except FileNotFoundError:
        print("Սխալ: LiveKit սերվերը տեղադրված չէ:")
        print("Խնդրում ենք տեղադրել այն հետևյալ հրահանգով. curl -sSL https://get.livekit.io | bash")
    except KeyboardInterrupt:
        print("\nՍերվերը կանգնեցված է:")

if __name__ == "__main__":
    run_livekit_server()