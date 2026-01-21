def gmail_domain(username,domain= "gmail.com"):
    return f"{username} @{domain}"

def yahoo_domain(username,domain= "yahoo.com"):
    return f"{username} @{domain}"

def domains(username,mails):
    return mails(username)

print(domains("gokul",gmail_domain))

print(domains("Bhakya",yahoo_domain))



