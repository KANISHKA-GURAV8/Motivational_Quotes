#####sending motivational quote ###########
import random
import datetime as dt
import smtplib

# my_email='kanigurav@gmail.com'
# password='kkqlnlbtbxucbxke'

now=dt.datetime.now()
day_of_week=now.weekday()
# print(day_of_week)

if day_of_week==6:
    with open('quotes.txt','r') as file:
      contents=file.read().splitlines()         #contents=file.readlines()
      random_q=random.choice(contents)

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:  # makes connection secure
      connection.starttls()
      connection.login(user='kanigurav@gmail.com',password='mdno wtre dgls wgaq')
      connection.sendmail(from_addr='kanigurav@gmail.com',
                    to_addrs="kanishkagurav@yahoo.com",
                    msg=f"Subject: Sunday Motivational Quotes \n\n {random_q}"
      )
      connection.close()
