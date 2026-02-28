import smtplib
from email.message import EmailMessage
from rich.console import Console

console = Console()

def send_email():
    console.print("[bold blue]Company Gmail Sender[/bold blue]\n")

    sender_email = console.input("Company Gmail: ")
    app_password = console.input("App Password: ")
    recipient = console.input("Recipient Email: ")
    subject = console.input("Subject: ")
    body_text = console.input("Message Text: ")

    # اسم الشركة (عدّل هنا لاحقًا)
    company_name = "بنك الإسكندرية"

    msg = EmailMessage()
    msg["From"] = f"{company_name} <{sender_email}>"
    msg["To"] = recipient
    msg["Subject"] = subject

    # نسخة نصية
    msg.set_content(body_text)

    # نسخة HTML
    html_content = f"""
    <html>
        <body style="font-family: Arial; background-color: #f4f4f4; padding:20px;">
            <div style="background:white; padding:20px; border-radius:10px;">
                <h2 style="color:#003366;">{company_name}</h2>
                <p>{body_text}</p>
                <hr>
                <small>© 2026 {company_name} - All rights reserved</small>
            </div>
        </body>
    </html>
    """

    msg.add_alternative(html_content, subtype="html")

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(sender_email, app_password)
            smtp.send_message(msg)
        console.print("[green]Email sent successfully![/green]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


if __name__ == "__main__":
    send_email()