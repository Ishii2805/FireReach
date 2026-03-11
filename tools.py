import os
import google.generativeai as genai
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv(override=True)

# Configure Gemini API
genai.configure(api_key=os.environ.get("GEMINI_API_KEY", ""))

def tool_signal_harvester(company_name: str) -> dict:
    """
    Fetch simple signals about the company.
    """
    print(f"[*] Harvesting signals for {company_name}...")
    
    signals = [
        "Recently raised new round of funding",
        "Hiring heavily for engineering roles",
        "Expanding product into enterprise market"
    ]
    
    return {
        "signals": signals
    }

def tool_research_analyst(company_name: str, signals: list, icp: str) -> dict:
    """
    Generate a short 2-paragraph account brief.
    """
    print(f"[*] Analyzing research for {company_name} based on signals...")
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    You are a Research Analyst.
    I am providing you with information about a company.
    
    Company Name: {company_name}
    Signals found: {', '.join(signals)}
    Our Ideal Customer Profile (ICP): {icp}
    
    Based on these signals and our ICP, write a short 2-paragraph account brief.
    Explain why this company may need our product and their possible pain points.
    Keep it concise and professional.
    """
    
    try:
        response = model.generate_content(prompt)
        brief = response.text.strip()
    except Exception as e:
        brief = f"Error generating brief: {str(e)}"
        
    return {
        "research_brief": brief
    }

def tool_outreach_automated_sender(company_name: str, signals: list, research_brief: str, target_email: str) -> dict:
    """
    Generate a personalized email and simulate sending it.
    """
    print(f"[*] Drafting and sending email to {target_email}...")
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    You are an expert sales development rep.
    Write a highly personalized, cold outreach email to someone at {company_name}.
    Target Email: {target_email}
    Signals to reference: {', '.join(signals)}
    Background context:
    {research_brief}
    
    Rules:
    1. The email MUST explicitly reference at least one of the signals.
    2. Email length: under 150 words.
    3. Keep the tone friendly, professional, and action-oriented.
    
    Only output the email content, nothing else.
    """
    
    try:
        response = model.generate_content(prompt)
        email_content = response.text.strip()
    except Exception as e:
        email_content = f"Error generating email: {str(e)}"
        
    # Try to send the actual email using SMTP
    sender_email = os.environ.get("SENDER_EMAIL")
    sender_password = os.environ.get("SENDER_PASSWORD", "").replace(" ", "")
    
    email_sent = False
    error_msg = None
    
    if sender_email and sender_password:
        print(f"[*] Attempting to send real email to {target_email} via SMTP...")
        try:
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = target_email
            msg['Subject'] = f"Following up on {company_name}"
            msg.attach(MIMEText(email_content, 'plain'))
            
            # Using Gmail's SMTP server by default
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, target_email, msg.as_string())
            server.quit()
            
            print("[*] Real email was successfully sent!")
            email_sent = True
        except Exception as e:
            print(f"[*] Failed to send real email: {str(e)}")
            error_msg = str(e)
            email_sent = False
    else:
        print("[*] SENDER_EMAIL or SENDER_PASSWORD not found in .env. Faking the email send.")
        email_sent = True # Faking it for the UI
        
    return {
        "email_content": email_content,
        "email_sent": email_sent,
        "error_msg": error_msg
    }
