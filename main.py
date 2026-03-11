from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
import uvicorn
from agent import run_firereach_agent

app = FastAPI(title="FireReach - Autonomous Outreach Engine")

@app.get("/", response_class=HTMLResponse)
async def get_ui():
    """
    Serve a simple HTML interface.
    """
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>FireReach</title>
        <style>
            body { 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                max-width: 800px; 
                margin: 40px auto; 
                padding: 20px; 
                background-color: #f0f2f5; 
            }
            .container { 
                background: white; 
                padding: 30px; 
                border-radius: 8px; 
                box-shadow: 0 4px 6px rgba(0,0,0,0.1); 
            }
            h1 { color: #1a73e8; margin-top: 0; }
            label { font-weight: bold; display: block; margin-top: 15px; margin-bottom: 5px; color: #333; }
            input, textarea { 
                width: 100%; 
                margin-bottom: 5px; 
                padding: 10px; 
                border: 1px solid #ccc; 
                border-radius: 4px; 
                box-sizing: border-box; 
                font-family: inherit;
            }
            button { 
                margin-top: 20px; 
                width: 100%; 
                padding: 12px 20px; 
                background-color: #1a73e8; 
                color: white; 
                border: none; 
                border-radius: 4px; 
                font-size: 16px; 
                cursor: pointer; 
                font-weight: bold; 
            }
            button:hover { background-color: #1557b0; }
            button:disabled { background-color: #999; cursor: not-allowed; }
            .result-box { 
                margin-top: 20px; 
                padding: 15px; 
                border-left: 4px solid #1a73e8; 
                background: #f8f9fa; 
                border-radius: 0 4px 4px 0; 
            }
            pre { 
                white-space: pre-wrap; 
                font-family: 'Consolas', 'Courier New', monospace; 
                font-size: 14px; 
                background: #eee; 
                padding: 10px; 
                border-radius: 4px; 
            }
            #results-spinner { text-align: center; margin-top: 20px; display: none; font-weight: bold; color: #1a73e8; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>FireReach – Autonomous Outreach Engine</h1>
            <p>A simple prototype demonstrating an agentic orchestration of three sequential tools.</p>
            
            <form onsubmit="runAgent(event)">
                <label>Company Name:</label>
                <input type="text" id="company_name" required value="Acme Corp">
                
                <label>Target Email:</label>
                <input type="email" id="target_email" required value="jane@acmecorp.com">
                
                <label>ICP (Ideal Customer Profile):</label>
                <textarea id="icp" rows="3" required>We sell high-end cybersecurity training to Series B startups.</textarea>
                
                <button type="submit" id="submit-btn">Run FireReach</button>
            </form>
            
            <div id="results-spinner">Executing Agent Workflow... Please wait.</div>

            <div id="results" style="display: none;">
                <h2 style="margin-top: 30px; border-bottom: 2px solid #ccc; padding-bottom: 10px;">Results</h2>
                
                <div class="result-box">
                    <h3 style="margin-top: 0">Step 1: Signals Harvested</h3>
                    <ul id="signals-list"></ul>
                </div>
                
                <div class="result-box">
                    <h3 style="margin-top: 0">Step 2: Research Brief</h3>
                    <p id="research-brief"></p>
                </div>
                
                <div class="result-box">
                    <h3 style="margin-top: 0">Step 3: Generated Outreach Email (Sent: <span id="email-sent" style="color: green;"></span>)</h3>
                    <pre id="email-content"></pre>
                </div>
            </div>
        </div>

        <script>
            async function runAgent(event) {
                event.preventDefault();
                
                const btn = document.getElementById('submit-btn');
                const spinner = document.getElementById('results-spinner');
                const resultsDiv = document.getElementById('results');
                
                btn.innerText = "Running Agent...";
                btn.disabled = true;
                resultsDiv.style.display = 'none';
                spinner.style.display = 'block';
                
                const companyName = document.getElementById('company_name').value;
                const targetEmail = document.getElementById('target_email').value;
                const icp = document.getElementById('icp').value;
                
                const formData = new FormData();
                formData.append('company_name', companyName);
                formData.append('target_email', targetEmail);
                formData.append('icp', icp);
                
                try {
                    const response = await fetch('/run-agent', {
                        method: 'POST',
                        body: formData
                    });
                    
                    if (!response.ok) {
                        throw new Error("HTTP " + response.status);
                    }
                    
                    const data = await response.json();
                    
                    // Display results
                    spinner.style.display = 'none';
                    resultsDiv.style.display = 'block';
                    
                    // Signals
                    const signalsList = document.getElementById('signals-list');
                    signalsList.innerHTML = '';
                    if (data.signals && data.signals.length > 0) {
                        data.signals.forEach(sig => {
                            let li = document.createElement('li');
                            li.innerText = sig;
                            signalsList.appendChild(li);
                        });
                    } else {
                        signalsList.innerHTML = '<li>No signals found.</li>';
                    }
                    
                    // Brief
                    document.getElementById('research-brief').innerText = data.research_brief || "No brief generated.";
                    
                    // Email
                    document.getElementById('email-content').innerText = data.email_content || "No email content generated.";
                    document.getElementById('email-sent').innerText = data.email_sent ? "Yes" : "No";
                    if (!data.email_sent) document.getElementById('email-sent').style.color = 'red';
                    
                } catch (error) {
                    spinner.style.display = 'none';
                    alert("Error running agent: " + error);
                } finally {
                    btn.innerText = "Run FireReach";
                    btn.disabled = false;
                }
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.post("/run-agent")
async def run_agent_endpoint(
    company_name: str = Form(...),
    target_email: str = Form(...),
    icp: str = Form(...)
):
    """
    Endpoint that receives user input, invokes the agent, 
    and returns the final collected data.
    """
    result = run_firereach_agent(
        company_name=company_name,
        target_email=target_email,
        icp=icp
    )
    return result

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
