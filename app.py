import gradio as gr

def finalized_hr_predictive_engine(name, designation, tenure_years, years_since_promo, appraisal_score, engagement_score, market_comp, criticality_level):
    
    # ----------------------------------------------------------------
    # RULE 1: IDENTIFY NEW JOINERS
    # ----------------------------------------------------------------
    is_new_joiner = (tenure_years == 0 and appraisal_score == 0)
    
    if is_new_joiner:
        total_risk = round((10 - engagement_score) * 10, 1)
        
        if total_risk >= 50:
            status, badge_color = "⚠️ EARLY FLIGHT RISK (Onboarding Friction)", "#ef4444" # Standard Red
            ai_status = "ACTION REQUIRED: HR Onboarding Intervention"
            retention_impact = "🟡 HIGH (Disrupted Talent Pipeline)"
            action_plan_html = """
            <ul style='margin-top: 5px; padding-left: 20px; color: #cbd5e1;'>
                <li><strong>🧩 Buddy System Assignment:</strong> Immediately pair this new hire with a senior peer buddy to clear cultural friction.</li>
                <li><strong>🎓 Onboarding Load Audit:</strong> Review if check-lists or tools are causing early frustration.</li>
            </ul>
            """
        else:
            status, badge_color = "🟢 ONBOARDING SUCCESS (Stable Assimilation)", "#22c55e" # Standard Green
            ai_status = "MONITOR: Standard Probation Tracking"
            retention_impact = "🟢 LOW (Standard Sunk Recruitment Cost)"
            action_plan_html = """
            <ul style='margin-top: 5px; padding-left: 20px; color: #cbd5e1;'>
                <li><strong>🚀 Maintain Momentum:</strong> Continue standard onboarding tracks without shifting targets early.</li>
            </ul>
            """
            
    # ----------------------------------------------------------------
    # RULE 2: STANDARD TENURED EMPLOYEES CORE LOGIC
    # ----------------------------------------------------------------
    else:
        if appraisal_score >= 90: appraisal_cat, appraisal_risk = "Outstanding Performer", 0
        elif appraisal_score >= 75: appraisal_cat, appraisal_risk = "Exceeds Expectations", 10
        elif appraisal_score >= 50: appraisal_cat, appraisal_risk = "Meets Expectations", 20
        elif appraisal_score >= 35: appraisal_cat, appraisal_risk = "Needs Improvement", 45
        else: appraisal_cat, appraisal_risk = "Unsatisfactory Performer", 60
            
        engagement_risk = (10 - engagement_score) * 4.0
        comp_risk = (1.0 - market_comp) * 35 if market_comp < 1.0 else 0
        
        if tenure_years < 1 or 1 <= tenure_years <= 4: tenure_modifier = 5
        elif 5 <= tenure_years <= 9: tenure_modifier = 0
        else: tenure_modifier = -10
            
        stagnation_risk = 0
        if years_since_promo > 3 and appraisal_score >= 75:
            stagnation_risk = years_since_promo * 4.5  
            
        criticality_factor = criticality_level * 1.5
        
        raw_risk = appraisal_risk + engagement_risk + comp_risk + tenure_modifier + stagnation_risk + criticality_factor
        total_risk = min(round(max(raw_risk, 0.0), 1), 100.0)
        
        # BACK TO 3 ORIGINAL ZONES (Red, Yellow, Green)
        if total_risk >= 75:
            status, badge_color = "🔴 CRITICAL RISK ZONE", "#ef4444" # Original Red
            ai_status = "CRITICAL: Trigger Succession & Immediate Stay Interview"
            retention_impact = "🔴 CRITICAL (Severe Operational Attrition Risk)"
        elif total_risk >= 45:
            status, badge_color = "🟡 HIGH RISK ZONE" , "#f59e0b" # Original Yellow
            ai_status = "WARNING: Proactive Policy Review Required"
            retention_impact = "🟡 HIGH (Significant Knowledge Gap Risk)"
        else:
            status, badge_color = "🟢 SAFE ZONE", "#22c55e" # Original Green
            ai_status = "STABLE: Standard Performance Track"
            retention_impact = "🟢 LOW (Manageable Dependencies)"

        # PRECISION DYNAMIC ACTION PLAN
        actions = []
        if total_risk >= 45: # Interventions triggered for High or Critical Zones
            if criticality_level >= 7:
                actions.append(f"<li><strong>👥 Succession Identification & Development:</strong> Due to a high Business Criticality of {criticality_level}/10, this employee is an operational single-point-of-failure. Immediately identify an internal successor and launch a cross-training framework to mitigate key-man risk.</li>")
            if market_comp < 1.0:
                actions.append(f"<li><strong>💸 Targeted Compensation Correction:</strong> Comp Ratio is below par ({market_comp}). Financial temptation is high. Recommend an off-cycle market-equity baseline adjustment.</li>")
            if years_since_promo > 3:
                actions.append(f"<li><strong>📈 Career Horizon Mapping:</strong> Employee has been stagnant for {years_since_promo} years without a role change. Define a clear 12-month promotion or lateral scale expansion path.</li>")
            if engagement_score < 5:
                actions.append(f"<li><strong>🎯 Retention Stay Interview:</strong> Low pulse score ({engagement_score}/10) indicates active detachment. Line manager must host a structured Stay Interview within 72 hours.</li>")
            if appraisal_score < 50:
                actions.append(f"<li><strong>🛠️ Performance Improvement Plan (PIP):</strong> Risk is driven by low appraisal ({appraisal_score}/100). Initiate a structured 60-day development feedback loop instead of pure cash incentives.</li>")
            if not actions:
                actions.append("<li><strong>⚖️ General Alignment Review:</strong> Conduct a routine 1-on-1 operational alignment review to identify hidden stressors.</li>")
        else:
            actions.append(f"<li><strong>🥇 Public Appreciation:</strong> Maintain high engagement ({engagement_score}/10) with routine project ownership and peer recognition.</li>")
            actions.append("<li><strong>📅 Annual Review Path:</strong> Keep the employee mapped to standard yearly career progression schedules.</li>")

        action_plan_html = f"""
        <strong style='color: #60a5fa;'>🎯 Tailored Prescriptive Actions for {name} ({appraisal_cat}):</strong>
        <ul style='margin-top: 10px; padding-left: 20px; color: #cbd5e1; display: flex; flex-direction: column; gap: 10px;'>
            {"".join(actions)}
        </ul>
        """

    # ----------------------------------------------------------------
    # RENDER INTERFACE CARD
    # ----------------------------------------------------------------
    result_html = f"""
    <div style='padding: 25px; border-radius: 12px; background-color: #0b1329; color: white; border: 2px solid #1e3a8a; font-family: sans-serif;'>
        <h3 style='margin-top:0; color: #38bdf8; font-size: 22px; border-bottom: 1px solid #1e3a8a; padding-bottom: 10px;'>🔮 AI Core Retention Engine Analysis</h3>
        
        <div style='display: flex; gap: 15px; margin: 15px 0; align-items: center;'>
            <div style='font-size: 32px; font-weight: bold; color: {badge_color};'>{total_risk}%</div>
            <div style='padding: 6px 12px; background-color: {badge_color}; color: white; border-radius: 20px; font-weight: bold; font-size: 14px;'>
                {status}
            </div>
        </div>
        
        <div style='display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 15px 0; padding: 12px; background-color: #030712; border-radius: 8px; border: 1px solid #1e3a8a;'>
            <div><span style='color: #64748b; font-size: 13px;'>ORGANIZATIONAL RETENTION IMPACT</span><br><strong style='color: white; font-size: 14px;'>{retention_impact}</strong></div>
            <div><span style='color: #64748b; font-size: 13px;'>SYSTEM LOG STATUS</span><br><strong style='color: #38bdf8; font-size: 14px;'>{ai_status}</strong></div>
        </div>
        
        <p style='font-size: 16px; margin: 5px 0; color: #94a3b8;'>Employee Target: <strong style='color: white;'>{name}</strong></p>
        <p style='font-size: 16px; margin: 5px 0; color: #94a3b8;'>Designation: <strong style='color: #38bdf8;'>{designation}</strong></p>
        <p style='font-size: 16px; margin: 5px 0; color: #94a3b8;'>Years Since Last Promotion: <strong>{years_since_promo} Years</strong></p>
        <p style='font-size: 16px; margin: 5px 0; color: #94a3b8;'>Business Criticality: <strong>{criticality_level} / 10</strong></p>
        
        <div style='margin-top: 20px; background-color: #111d37; padding: 15px; border-radius: 8px; border-left: 4px solid {badge_color};'>
            <p style='margin-top: 0; font-weight: bold; font-size: 16px; color: white;'>📋 Prescriptive Action Directives:</p>
            {action_plan_html}
        </div>
    </div>
    """
    return result_html

# CSS Overrides
blue_theme_css = """
.gradio-container { background-color: #030712 !important; }
input[type='range'] { accent-color: #2563eb !important; }
.gr-button-primary, button.primary { background: linear-gradient(135deg, #1d4ed8 0%, #2563eb 100%) !important; color: white !important; border: 1px solid #3b82f6 !important; box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2); }
div.form { background-color: #0b1329 !important; border: 1px solid #1e3a8a !important; }
"""

with gr.Blocks(title="Predictive AI HR Module", css=blue_theme_css) as demo:
    gr.Markdown("<h1 style='text-align: center; color: #38bdf8; margin-bottom: 0;'>🤖 Enterprise-Grade Predictive AI HR Module</h1>")
    gr.Markdown("<p style='text-align: center; color: #94a3b8; font-size: 16px;'>Live Attrition Risk Simulation Based on Real Sheet Parameters</p>")
    
    with gr.Row():
        with gr.Column(scale=11):
            gr.Markdown("<h3 style='color: #f1f5f9; border-bottom: 1px solid #1e3a8a; padding-bottom: 5px;'>📥 Employee Structural Data</h3>")
            with gr.Row():
                emp_name = gr.Textbox(label="Employee Name", value="Fahad Murtaza Kazi", placeholder="Enter name...")
                emp_desig = gr.Textbox(label="Designation", value="Team Lead Litigation", placeholder="Enter role/title...")
            
            with gr.Row():
                tenure = gr.Slider(label="Tenure (Years of Active Service)", minimum=0, maximum=25, value=4, step=1)
                years_since_promo = gr.Slider(label="Years Since Last Promotion", minimum=0, maximum=15, value=2, step=1)
                
            gr.Markdown("<h3 style='color: #f1f5f9; border-bottom: 1px solid #1e3a8a; padding-bottom: 5px;'>📉 Verified Environmental Drivers</h3>")
            with gr.Row():
                appraisal = gr.Slider(label="Last Year Appraisal Score (0 to 100)", minimum=0, maximum=100, value=32, step=1)
                engagement = gr.Slider(label="Current Engagement Pulse Score (1-10)", minimum=1, maximum=10, value=4, step=1)
                
            with gr.Row():
                market_comp = gr.Slider(label="Market Comp Ratio (1.0 = Average Market Standard Pay)", minimum=0.4, maximum=2.0, value=0.83, step=0.01)
                criticality = gr.Slider(label="Business Criticality Rating (1-10)", minimum=1, maximum=10, value=10, step=1)
            
            submit_btn = gr.Button("🚀 Run AI Retention Engine Simulation", variant="primary")
            
        with gr.Column(scale=9):
            gr.Markdown("<h3 style='color: #f1f5f9; border-bottom: 1px solid #1e3a8a; padding-bottom: 5px;'>📤 Dynamic AI Output Simulator</h3>")
            output_area = gr.HTML(value="<div style='padding: 30px; background-color: #0b1329; border-radius:12px; color:#64748b; text-align: center; border: 2px dashed #1e3a8a; margin-top: 15px; font-family: sans-serif;'>Modify structural inputs on the left dashboard configuration panel and execute to calculate real-time corporate action parameters.</div>")

    submit_btn.click(
        fn=finalized_hr_predictive_engine, 
        inputs=[emp_name, emp_desig, tenure, years_since_promo, appraisal, engagement, market_comp, criticality], 
        outputs=output_area
    )

demo.launch()