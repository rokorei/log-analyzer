def analyze(logs):
    from datetime import datetime
    failed = 0
    success = 0
    unknown = 0
    failed_users = {}
    failed_ips = {}
    for log in logs:
        if log.strip() == "":
            continue
        if "failed" in log:
            failed = failed + 1
            name = log.split()[0]
            if name in failed_users:
                failed_users[name] = failed_users[name] + 1
            else:
                failed_users[name] = 1
            ip = log.split()[3]
            if ip in failed_ips:
                    failed_ips[ip] = failed_ips[ip] + 1
            else:
                failed_ips[ip] = 1
            print(log.strip())
        elif "success" in log:
            success = success + 1
        else:
            unknown = unknown + 1
    total = failed + success + unknown
    if total > 0:
        success_rate = success / total * 100
    else:
        success_rate = 0
    if failed_users:
            most_failed = max(failed_users, key=failed_users.get)
    else:
            most_failed = "none"
    print("Failed:", failed)
    print("Success:", success)
    print("Unknown:", unknown)
    print("Total:", total)
    print(f"Success rate: {success_rate:.1f}%")
    print("Most failed user:", most_failed)
    print(failed_users)
    print(failed_ips)
    for ip in failed_ips:
        if failed_ips[ip] >= 3:
            print("ALERT:IP", ip, "failed", failed_ips[ip], "times")
    for name in failed_users:
        if failed_users[name] >= 3:
            print("ALERT:", name, "failed", failed_users[name], "times")
    if failed > 2:
        print("ALERT: too many failed logins!")
    else:
        print("All good - no attack")
    with open("report.txt", "w") as report:
        report.write(f"Time: {datetime.now()}\n")
        report.write(f"Failed: {failed}\n")
        report.write(f"Success: {success}\n")
        report.write(f"Unknown: {unknown}\n")
        report.write(f"Total: {total}\n")
        report.write(f"Success rate: {success_rate:.1f}%\n")
        report.write(f"Most failed user: {most_failed}\n")
        report.write(f"Failed users: {failed_users}\n")
        report.write(f"Failed IPs: {failed_ips}\n")
        for name in failed_users:
            if failed_users[name] >= 3:
                report.write(f"ALERT: {name} failed {failed_users[name]} times\n")
        for ip in failed_ips:
            if failed_ips[ip] >= 3:
                report.write(f"ALERT: IP {ip} failed {failed_ips[ip]} times\n")


file = open("logs.txt")
logs = file.readlines()
analyze(logs)

