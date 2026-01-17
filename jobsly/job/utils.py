from django.core.mail import EmailMultiAlternatives
from django.conf import settings

def send_application_status_email(application, status):
    applicant_email = application.email

    subject = "Application Status Update"
    from_email = settings.EMAIL_HOST_USER
    to = [applicant_email]

    text_content = f"Your application status is now: {status}."
    html_content = f"""
    <html>
    <body>
        <h3>Application Update</h3>
        <p>Hello {application.name},</p>
        <p>Your application status has been updated to:</p>
        <h2>{status}</h2>
        <p>Thank you for applying!</p>
    </body>
    </html>
    """

    msg = EmailMultiAlternatives(subject, text_content, from_email, to)
    msg.attach_alternative(html_content, "text/html")
    msg.send()
def send_registration_email(user):
    subject = "Welcome to Jobsly!"
    from_email = settings.EMAIL_HOST_USER
    to = [user.email]

    text_content = f"Welcome {user.username} to Jobsly!"
    html_content = f"""
    <html>
    <body>
        <h3>Welcome to Jobsly, {user.username}!</h3>
        <p>Thank you for registering with us. We're excited to have you on board.</p>
        <p>Start exploring job opportunities today!</p>
    </body>
    </html>
    """

    msg = EmailMultiAlternatives(subject, text_content, from_email, to)
    msg.attach_alternative(html_content, "text/html")
    msg.send()
def send_application_confirmation_email(application):
    applicant_email = application.email

    subject = "Application Received"
    from_email = settings.EMAIL_HOST_USER
    to = [applicant_email]

    text_content = f"Dear {application.name}, your application for the position of {application.job.title} has been received."
    html_content = f"""
    <html>
    <body>
        <h3>Application Confirmation</h3>
        <p>Dear {application.name},</p>
        <p>We have received your application for the position of <strong>{application.job.title}</strong> at <strong>{application.job.company.name}</strong>.</p>
        <p>We will review your application and get back to you soon.</p>
        <p>Thank you for applying!</p>
    </body>
    </html>
    """

    msg = EmailMultiAlternatives(subject, text_content, from_email, to)
    msg.attach_alternative(html_content, "text/html")
    msg.send()
def codeemail(user,code):
    subject = "Password Reset Code"
    from_email = settings.EMAIL_HOST_USER
    to = [user.email]

    text_content = f"Your password reset code is: {code}."
    html_content = f"""
    <html>
    <body>
        <h3>Password Reset Request</h3>
        <p>Hello {user.username},</p>
        <p>You have requested to reset your password. Use the following code to proceed:</p>
        <h2>{code}</h2>
        <p>This code is valid for 15 minutes.</p>
        <p>If you did not request a password reset, please ignore this email.</p>
    </body>
    </html>
    """

    msg = EmailMultiAlternatives(subject, text_content, from_email, to)
    msg.attach_alternative(html_content, "text/html")
    msg.send()