emails = [
    "ravi@gmail.com",
    "anita@yahoo.com",
    "kiran@gmail.com",
    "suresh@gmail.com",
    "meena@yahoo.com"
]

total_emails = len(emails)
domain_count = {}

for email in emails:
    domain = email.split("@")[1]

    if domain in domain_count:
        domain_count[domain] += 1
    else:
        domain_count[domain] = 1

for domain in domain_count:
    percentage = (domain_count[domain] / total_emails) * 100
    print(f"{domain}: {int(percentage)}%")
