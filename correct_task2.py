def count_valid_emails(emails):
    count = 0

    for email in emails:
        if "@" in email:
            local, _, domain = email.partition("@")
            if local and "." in domain:
                count += 1

    return count
