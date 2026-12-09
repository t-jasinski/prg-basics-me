import re

email_file = 'email.txt'

with open(email_file, 'r', encoding='utf-8') as file:
    email = file.read()

sender_pattern = r'From:.*<(.+?)>'
recipient_pattern = r'To:.*<(.+?)>'
subject_pattern = r'Subject: (.*)'
body_pattern = r'\n\n(.*)'

# extract information
sender = re.search(sender_pattern, email)
recipient = re.search(recipient_pattern, email)
subject = re.search(subject_pattern, email)
body = re.search(body_pattern, email, re.DOTALL)

# print results
print('Sender:', sender.group(1))
print('Recipient:', recipient.group(1))
print('Subject:', subject.group(1))
print('Body:', body.group(1))