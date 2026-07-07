import json
from groq import Groq

def generate_executive_presentation(project_a_json, project_b_json):
    """
    Takes the weekly outputs from Phase 2 and synthesizes them into a strategic,
    thematic 5-7 slide presentation outline for executive leadership.
    """
    
    # Grabs the key safely from your local .env configuration 
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    
    prompt = f"""
    You are an elite PMO Director preparing a monthly cross-portfolio presentation for a Vice President. 
    Instead of just listing out each project sequentially, you must synthesize the data into macro thematic trends, systemic risks, and strategic operational insights.
    
    Here is the weekly health report data from the active projects:
    
    --- PROJECT A DATA ---
    {json.dumps(project_a_json, indent=2)}
    
    --- PROJECT B DATA ---
    {json.dumps(project_b_json, indent=2)}
    
    ----------------------
    
    Generate a comprehensive 5 to 7 slide executive presentation framework. 
    For EACH slide, provide:
    1. Slide Title
    2. Executive Focus (What the VP should focus on)
    3. 3-4 Impactful Bullet Points (written in a confident, polished corporate tone)
    4. Speaker Notes (Strategic commentary for the VP to say out loud)
    
    Ensure your narrative captures the fact that both initiatives are major S2P implementations experiencing constraints (one hidden/Amber, one overt/Red), indicating potential systemic challenges in resource alignment or data collection across client accounts.
    """
    
    print("🧠 Synthesizing project trends and crafting presentation...")
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a strategic Enterprise PMO consultant who writes exceptional executive briefings."},
            {"role": "user", "content": prompt}
        ]
    )
    
    return completion.choices[0].message.content

if __name__ == "__main__":
    # Hardcoded outputs from your successful Phase 2 run
    project_a_report = {
        "project_name": "Zycus - Titan S2P Implementation (Outokumpu)",
        "project_manager": "Aftab Hashambhai",
        "calculated_rag_status": "AMBER",
        "reasoning": "The project's calculated RAG status is Amber due to the presence of active blockers, a high 'At Risk' rating, and minor milestone slips indicated by qualitative logs. Although the Schedule Health is reported as 'Green', the lack of specific Schedule Variance data and the high number of tasks 'Not Started' suggest potential for slippage. The '% Complete' is 0.71.",
        "top_blockers_and_risks": [
            "Parallel phase 1 activities impacting onsite workshop dates",
            "High 'At Risk' rating",
            "Incomplete data for project milestones"
        ],
        "recommended_actions": [
            "Develop a mitigation plan for parallel phase 1 activities",
            "Conduct a thorough risk assessment to address the high 'At Risk' rating",
            "Monitor and update the project schedule to reflect actual progress"
        ]
    }
    
    project_b_report = {
        "project_name": "Zycus - UniSan S2P Implementation",
        "project_manager": "Rajat Bothra",
        "calculated_rag_status": "RED",
        "reasoning": "The project's Schedule Health is explicitly indicated as 'Red', and the project is marked as 'At Risk' with a high level of risk, indicating severe issues. Although the Schedule Variance is null, the '% Complete' is at 0.44 which combined with the other indicators suggests significant structural challenges.",
        "top_blockers_and_risks": [
            "High risk level",
            "Explicit 'Red' Schedule Health indicator",
            "Potential delays due to 'At Risk' status"
        ],
        "recommended_actions": [
            "Assess and address the root causes of the 'Red' Schedule Health",
            "Develop a mitigation plan for the high-risk level",
            "Provide regular progress updates to stakeholders"
        ]
    }
    
    print("--- 📊 Starting Executive Monthly Synthesizer 📊 ---")
    presentation_content = generate_executive_presentation(project_a_report, project_b_report)
    
    print("\n========================================================")
    print("🎯 STRATEGIC EXECUTIVE BRIEFING GENERATED:")
    print("========================================================\n")
    print(presentation_content)
    
    # Save the output text directly into a markdown document
    with open("monthly_executive_briefing.md", "w", encoding="utf-8") as f:
        f.write(presentation_content)
        
    print("\n--- ✅ Phase 3 Complete: Briefing saved to monthly_executive_briefing.md ---")