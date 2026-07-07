import pandas as pd
import json
import os
from groq import Groq

def read_excel_summary(file_path):
    """
    Opens the Excel workbook, reads the 'Summary' sheet, and extracts the key-value pairs.
    """
    cleaned_data = {}
    if not os.path.exists(file_path):
        print(f"⚠️ Warning: File not found at {file_path}")
        return cleaned_data

    try:
        # Read the 'Summary' sheet explicitly
        df = pd.read_excel(file_path, sheet_name="Summary", header=None)
        
        for _, row in df.iterrows():
            if len(row) >= 2 and pd.notna(row[0]):
                key = str(row[0]).strip()
                val = str(row[1]).strip()
                
                if val in ["#UNPARSEABLE", "nan", "", "None"]:
                    cleaned_data[key] = None
                else:
                    try:
                        if "%" in val:
                            cleaned_data[key] = float(val.replace('%', '')) / 100
                        elif "." in val:
                            cleaned_data[key] = float(val)
                        elif val.isdigit():
                            cleaned_data[key] = int(val)
                        else:
                            cleaned_data[key] = val
                    except ValueError:
                        cleaned_data[key] = val
    except Exception as e:
        print(f"💥 Error reading sheet 'Summary' from {file_path}: {e}")
        
    return cleaned_data


def read_excel_comments(file_path):
    """
    Safely opens the Excel workbook and extracts raw string text from the 'Comments' sheet if it exists.
    """
    if not os.path.exists(file_path):
        return "No comments file found."
        
    try:
        # Check if 'Comments' sheet exists by loading sheet names
        xl = pd.ExcelFile(file_path)
        if "Comments" in xl.sheet_names:
            df = pd.read_excel(file_path, sheet_name="Comments")
            # Convert entire dataframe contents into a text block for the LLM
            return df.to_string(index=False)[:2000]
    except Exception:
        pass
    
    return "No additional text comments available for this project."


def run_groq_health_agent(project_summary_data, comments_text="No additional comments."):
    """
    Feeds the cleaned data to the Groq API using JSON mode to get a robust RAG report.
    """
    # 🔴 PASTE YOUR GROQ API KEY HERE DIRECTLY
    # Grabs the key securely from the environment variables
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    
    system_instruction = """
    You are a precise PMO analytical agent that outputs strictly structured project summaries.
    You MUST respond with a valid JSON object matching this schema structure exactly:
    {
      "project_name": "String",
      "project_manager": "String",
      "calculated_rag_status": "GREEN, AMBER, or RED",
      "reasoning": "Plain-English explanation of why this color was assigned based on data logic.",
      "top_blockers_and_risks": ["List", "of", "strings"],
      "recommended_actions": ["List", "of", "strings"]
    }
    """

    prompt = f"""
    Analyze the following project health signals based on this RAG framework:
    - GREEN: Schedule Variance <= 5%, no critical path milestones missed, neutral/positive sentiment.
    - AMBER: Schedule Variance 6%-15%, minor milestone slips, active blockers present with clear path.
    - RED: Schedule Variance > 15%, critical milestones missed, severe blockers, or explicit 'Red' indicators.
    
    --- DATA TO ANALYZE ---
    Project Metrics:
    {json.dumps(project_summary_data, indent=2)}
    
    Qualitative Logs / Comments:
    {comments_text}
    ----------------------
    
    Handle null values or unparseable data points gracefully by relying on secondary fields like '% Complete' or text logs.
    """
    
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # Updated to the active production model
        messages=[
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}
    )
    
    return json.loads(completion.choices[0].message.content)


if __name__ == "__main__":
    print("--- 🚀 Starting Groq Excel Health Agent 🚀 ---")
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # Map directly to your 2 main Excel workbooks
    project_a_path = os.path.join(BASE_DIR, "data", "S2P Project.xlsx")
    project_b_path = os.path.join(BASE_DIR, "data", "Project Plan B.xlsx")
    
    # 1. Process S2P Project (Outokumpu)
    print("\nAnalyzing S2P Project Excel File...")
    otk_summary = read_excel_summary(project_a_path)
    otk_comments = read_excel_comments(project_a_path)
    
    otk_report = run_groq_health_agent(otk_summary, otk_comments)
    print(json.dumps(otk_report, indent=2))
    
    # 2. Process Project Plan B (UniSan)
    print("\nAnalyzing Project Plan B Excel File...")
    unisan_summary = read_excel_summary(project_b_path)
    unisan_comments = read_excel_comments(project_b_path)  # Handles it if 'Comments' sheet doesn't exist
    
    unisan_report = run_groq_health_agent(unisan_summary, unisan_comments)
    print(json.dumps(unisan_report, indent=2))
    
    print("\n--- ✅ Phase 2 Complete: Weekly RAG Metrics Extracted Directly from Excel Files! ---")