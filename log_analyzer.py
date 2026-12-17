def analyze(logs):
    failed = 0
    success = 0
    for log in logs:
        if "failed" in log:
            failed = failed + 1
        else:
            success = success + 1
    print("Failed:", failed)
    print("Success:", success)
    if failed > 2:
        print("ALERT: too many failed logins!")
    else:
        print("All good - no attack")
logs1 = [
    "Alex login failed",
    "Emma login success",
    "Liam login failed",
    "Alex login failed",
    "Emma login failed"
]
analyze(logs1)
logs2 = [
    "Alex login success",
    "Emma login failed",
    "Liam login success"
]
analyze(logs2)

file = open("logs.txt")
logs = file.readlines()
analyze(logs)