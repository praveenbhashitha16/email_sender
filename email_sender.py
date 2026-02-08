# ======It's work=====
# import smtplib
# from email.message import EmailMessage

# email = EmailMessage()
# email['from'] = 'Praveen Bhashitha'
# email['to'] = 'praveenbhashitha16@gmail.com'
# email['subject'] = 'You won 1,000,000 dollors!'

# email.set_content('I am a python master!')

# with smtplib.SMTP(host = 'smtp.gmail.com',port = 587) as smtp:
#     smtp.ehlo()
#     smtp.starttls()
#     smtp.login('praveenbhashitha22@gmail.com','dwvc rjbq hqgk kdoc')    
#     smtp.send_message(email)
#     print('all good boss!')


# ========It's work =========
import smtplib
from email.message import EmailMessage
from string import Template
from pathlib import Path

html = Template(Path('index.html').read_text())
email = EmailMessage()
email['from'] = 'Praveen Bhashitha'
email['to'] = 'praveenbhashitha22@gmail.com'
email['subject'] = 'You won 1,000,000 dollors!'


email.set_content(html.substitute({'name': 'nethmini'}),'html')

with smtplib.SMTP(host = 'smtp.gmail.com',port = 587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login('praveenbhashitha22@gmail.com','dwvc rjbq hqgk kdoc')    
    smtp.send_message(email)
    print('all good boss!')

