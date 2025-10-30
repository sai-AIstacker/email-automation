import pandas as pd
import yagmail
from dotenv import load_dotenv
import os
import time
load_dotenv()
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
YOUR_NAME = os.getenv("YOUR_NAME")
yag = yagmail.SMTP(user=EMAIL_ADDRESS, password=EMAIL_PASSWORD)
data = pd.read_excel("data.xlsx", engine="openpyxl")
data = data.rename(columns={
    'Name': 'HR_Name',
    'Email': 'Email',
    'Title': 'Position',
    'Company': 'Company'
})
resume_path = "resume.pdf"
print("\n Starting of sai's email automation...\n")
for index, row in data.iterrows():
    hr_name = row["HR_Name"]
    hr_email = row["Email"]
    position = row["Position"]
    company = row["Company"]

    subject = f"Application for {position} at {company}"

    body = f"""
Dear {hr_name},

I hope this message finds you well.

I am writing to express my interest in the {position} position at {company}. 
I have attached my resume for your kind review. I would be grateful for an opportunity 
to discuss how my background and skills align with your team's goals.

Thank you for your time and consideration.

Warm regards,  
{YOUR_NAME}  
{EMAIL_ADDRESS}
    """

    try:
        yag.send(
            to=hr_email,
            subject=subject,
            contents=body,
            attachments=resume_path
        )

        print(f" From: {YOUR_NAME} <{EMAIL_ADDRESS}>")
        print(f"  To: {hr_name} <{hr_email}>")
        print(f" Subject: {subject}")
        print(" Resume attached successfully.\n")

        time.sleep(3)  

    except Exception as e:
        print(f" Failed to send email to {hr_email}. Error: {e}\n")

print("all set yo yo ")
