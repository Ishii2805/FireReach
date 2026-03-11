from tools import (
    tool_signal_harvester,
    tool_research_analyst,
    tool_outreach_automated_sender
)

def run_firereach_agent(company_name: str, target_email: str, icp: str) -> dict:
    """
    Step-by-step agent workflow!
    """
    
    # Step 1: Harvester
    print(f"\n--- Running FireReach Agent for {company_name} ---")
    
    harvester_result = tool_signal_harvester(company_name)
    signals = harvester_result.get("signals", [])
    
    # Step 2: Analyst
    analyst_result = tool_research_analyst(company_name, signals, icp)
    research_brief = analyst_result.get("research_brief", "")
    
    # Step 3: Outreach Sender
    outreach_result = tool_outreach_automated_sender(company_name, signals, research_brief, target_email)
    email_content = outreach_result.get("email_content", "")
    email_sent = outreach_result.get("email_sent", False)
    
    print("--- Agent execution complete ---\n")
    
    return {
        "signals": signals,
        "research_brief": research_brief,
        "email_content": email_content,
        "email_sent": email_sent
    }
