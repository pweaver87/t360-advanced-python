def send_email(subject,body,to,cc=None):
    print(f"Sending email to: {to}")
    print(f"Sending email to: {subject}")
    print(f"Sending email to: {body}")

    if cc is None:
        print(f"Sending email to: {to}")
    else:
        print(f"Sending email to: {to} with CC: {cc}")

send_email("Meeting reminder", "Don't forget the meeting at 10", "recipient@example.com")
send_email("Meeting reminder", "Don't forget the meeting at 10", "recipient@example.com", cc="somebody_else@example.com")