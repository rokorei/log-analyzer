def analyze(logs):
    failed = 0
    success = 0
    for log in logs:
        if "failed" in log:
            failed = failed + 1
            print(log.strip())
        else:
            success = success + 1
    print("Failed:", failed)
    print("Success:", success)
    if failed > 2:
        print("ALERT: too many failed logins!")
    else:
        print("All good - no attack")


file = open("logs.txt")
logs = file.readlines()
analyze(logs)