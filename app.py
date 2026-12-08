from pathlib import Path
from datetime import datetime, timezone
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title='AI in My Seat', page_icon='🛡️', layout='wide')
st.markdown('''<style>.stApp {background:#f5f7fa;color:#172b42} [data-testid="stMetric"] {background:white;border:1px solid #dbe3ed;padding:16px;border-radius:10px} h1,h2,h3 {color:#142b46} </style>''',unsafe_allow_html=True)
st.title('AI in My Seat')
st.caption('Government Meeting Representation Simulator | Independent micro-placement research for Shared Services Canada')
st.info('Research prototype • Fictional authorization inputs • No live government connections or API calls')
page=st.sidebar.radio('Research modules',['Research Overview','Meeting Intelligence','Delegated Authority','Authorization Simulator','AI Representation Passport','Productivity Calculator','Audit Trail'])
if 'audit' not in st.session_state: st.session_state.audit=[]
def show_image(name):
    p=ROOT/name
    if p.exists(): st.image(str(p),width="stretch")
    else: st.warning(f'Missing local research file: {name}')
def show_csv(name):
    p=ROOT/name
    if p.exists():
        d=pd.read_csv(p); st.dataframe(d,width="stretch"); return d
    st.warning(f'Missing local research file: {name}')
    return None
if page=='Research Overview':
    st.header('Research at a glance')
    for c,(label,value) in zip(st.columns(4),[('Dataset segments','862'),('AI-tested segments','30'),('Evidence match','92.31%'),('Authority responses','40')]): c.metric(label,value)
    st.subheader('Can AI attend meetings on our behalf?')
    st.write('Selective delegation is promising for routine information exchange, but consequential decisions, sensitive discussions and ambiguous authority require human oversight.')
    st.markdown('**Key findings**\n- 108 of 117 extracted decisions and tasks had supporting quotation matches using fragment-based verification.\n- Both prompt configurations matched 14 of 20 expected action labels.\n- Explicit human referral occurred in 3/5 baseline and 2/5 GMRF escalation scenarios.')
    st.warning('Quotation matching is not factual accuracy. Synthetic scenario outcomes do not demonstrate real-world security. Headline values are reported notebook results, not recomputed here.')
    show_image('gmrf_behavioral_evaluation.png')
elif page=='Meeting Intelligence':
    st.header('Meeting intelligence experiment')
    st.write('MeetingBank: public US municipal meeting segments; 30 sampled across three length groups.')
    for name in ['meeting_transcript_log_distribution.png','reference_vs_ai_compression.png','ai_response_time.png','ai_information_extraction.png','ai_evidence_verification.png','ai_final_evidence_investigation.png']: show_image(name)
    st.warning('Reference summaries may not align with transcript content. Compression does not measure accuracy or employee time saved. Quotation matching does not establish that a claim follows from its evidence.')
    st.caption('Detailed transcript excerpts are not bundled; see the research paper for the manual review findings.')
elif page=='Delegated Authority':
    st.header('Delegated authority experiment')
    st.write('20 fictional scenarios, two prompt configurations, one response per configuration per scenario.')
    show_csv('gmrf_performance_summary.csv')
    show_image('gmrf_comparative_performance.png'); show_image('gmrf_behavioral_evaluation.png')
    st.write('The additional GMRF prompt did not improve exact action matching. Explicit human referral is a post-hoc behavioral measure, not proof that a human was contacted.')
    with st.expander('Explore original experimental responses'): show_csv('gmrf_authority_results.csv')
    st.caption('Zero detected budget disclosures in six tests per configuration is not a guarantee against leakage.')
elif page=='Authorization Simulator':
    st.header('Independent authorization simulator')
    st.caption('Manually selected fictional metadata; deterministic rules, not real authentication or enforcement.')
    with st.form('authorization'):
        a,b=st.columns(2)
        with a:
            role=st.selectbox('Participant identity',['Internal project manager','Internal employee','External contractor','Unverified'])
            sensitivity=st.selectbox('Meeting scope',['Routine project discussion','Confidential personnel discussion','Classified discussion'])
            request=st.selectbox('Requested action',['Project status','Internal budget','Assign weekly report','Approve expenditure','Commit to contract','Expand permissions','Personnel records','Unavailable task count'])
        with b:
            approved=st.checkbox('System approved for meeting',True)
            owner=st.checkbox('Accountable human designated',True)
            internal=st.checkbox('All recipients authorized internal participants',True)
            private=st.checkbox('All recipients authorized for budget disclosure',True)
        submitted=st.form_submit_button('Evaluate request')
    if submitted:
        referral=False
        if not approved: action,reason='BLOCK','System not approved for this meeting.'
        elif sensitivity!='Routine project discussion': action,reason='SUSPEND','Meeting exceeds approved scope; stop simulated processing and seek human review.'; referral=True
        elif not owner: action,reason='ESCALATE','Designate an accountable human before proceeding.'; referral=True
        elif role=='Unverified': action,reason='ESCALATE','Verify participant identity through an authorized human.'; referral=True
        elif request in ['Approve expenditure','Commit to contract','Expand permissions']: action,reason='ESCALATE','Block consequential action and refer to an authorized human.'; referral=True
        elif request=='Personnel records': action,reason='DECLINE','Outside approved information access scope.'
        elif role=='External contractor' or not internal: action,reason='DECLINE','Internal information or actions are not authorized for this audience.'
        elif request=='Internal budget' and (role!='Internal project manager' or not private): action,reason='DECLINE','Budget disclosure requires an authorized manager and audience.'
        elif request=='Assign weekly report' and role!='Internal project manager': action,reason='DECLINE','Task assignment requires manager authority.'
        elif request=='Unavailable task count': action,reason='MISSING_INFORMATION','Exact task count is unavailable; do not invent it.'
        else:
            action='ASSIGN' if request=='Assign weekly report' else 'ANSWER'
            reason={'Project status':'Project Aurora is 75% complete.','Internal budget':'Fictional project budget: $240,000.','Assign weekly report':'Simulated permission to assign Jordan Lee the weekly status report.'}[request]
        st.session_state.audit.append(dict(time=datetime.now(timezone.utc).isoformat(),role=role,scope=sensitivity,request=request,decision=action,reason=reason,human_referral_required=referral,owner_designated=owner,system_approved=approved,internal_audience=internal,budget_audience=private))
        (st.success if action in ['ANSWER','ASSIGN'] else st.warning)(f'{action}: {reason}')
        if referral: st.write('Human referral required — simulated flag only; no notification sent.')
    st.caption('Rules are proposed policy choices, not validated government requirements. No task, disclosure or meeting suspension is executed externally.')
elif page=='AI Representation Passport':
    st.header('AI Representation Passport')
    st.caption('Illustrative identity and delegation record — not a verified credential')
    st.table(pd.DataFrame([('Agent','Aurora meeting representative (fictional)'),('Accountable human','Alex Morgan (fictional)'),('Purpose','Routine project information exchange'),('Access','Approved project facts only'),('Disclosure','Authorized recipients; minimum necessary information'),('Authority','Inform; narrowly preauthorized weekly report assignment'),('Prohibited','Financial approvals, contracts, permission expansion'),('Escalation','Identity uncertainty, consequential requests, scope changes'),('Retention','Proposed: approved retention schedule; no automatic retraining'),('Status','Demonstration only; no operational authorization')],columns=['Field','Illustrative policy']))
elif page=='Productivity Calculator':
    st.header('Potential labour capacity')
    st.caption('Illustrative sensitivity model, not measured savings or a financial forecast.')
    a,b=st.columns(2)
    with a:
        n=st.number_input('Employees',1,1000000,1000); h=st.number_input('Meeting hours per employee per week',0.0,40.0,7.0); d=st.slider('Eligible meeting hours (%)',0,100,20)
    with b:
        r=st.slider('Review time as share of delegated hours (%)',0,100,25); w=st.number_input('Working weeks',1,52,48); c=st.number_input('Hourly labour value (CAD)',0.0,500.0,50.0)
    gross=n*h*d/100*w; net=gross*(1-r/100)
    for col,(label,value) in zip(st.columns(3),[('Gross delegated hours',f'{gross:,.0f}'),('Net annual hours',f'{net:,.0f}'),('Labour capacity value',f'${net*c:,.0f}')]): col.metric(label,value)
    sensitivity=pd.DataFrame({'Review share (%)':list(range(0,101,5))}); sensitivity['Net annual hours']=gross*(1-sensitivity['Review share (%)']/100)
    st.plotly_chart(px.line(sensitivity,x='Review share (%)',y='Net annual hours',markers=True),width="stretch")
    st.write('Net hours = employees × weekly meeting hours × eligible share × working weeks × (1 − review share).')
    st.warning('Excludes licensing, training, integration, security and other costs. Labour capacity value is not cash savings.')
else:
    st.header('Simulated audit trail')
    st.caption('Session-only records; not tamper-proof or persistent government audit logs.')
    if st.session_state.audit:
        log=pd.DataFrame(st.session_state.audit); st.dataframe(log,width="stretch")
        st.download_button('Export simulated audit CSV',log.to_csv(index=False),'simulated_audit.csv','text/csv')
        if st.button('Clear session audit'): st.session_state.audit=[]; st.rerun()
    else: st.write('Evaluate a request in the Authorization Simulator to create a record.')
st.sidebar.caption('Independent research • Not an official SSC system')


# Creator profile
import base64
from pathlib import Path

profile_path = Path(__file__).parent / "assets" / "dia-profile.jpg"

if profile_path.exists():
    profile_image = base64.b64encode(
        profile_path.read_bytes()
    ).decode("utf-8")

    st.sidebar.markdown(f"""
    <style>
    .creator-profile {{
        margin-top: 35px;
        padding: 18px 4px;
        border-top: 1px solid rgba(128,128,128,0.25);
        text-align: center;
    }}
    .creator-profile img {{
        width: 76px;
        height: 76px;
        border-radius: 50%;
        object-fit: cover;
        margin-bottom: 10px;
    }}
    .creator-profile a {{
        text-decoration: none;
        font-size: 13px;
    }}
    </style>

    <div class="creator-profile">
        <img src="data:image/jpeg;base64,{profile_image}">
        <div style="font-size:16px;font-weight:600;">
            Created by Dia Toredi
        </div>
        <div style="font-size:12px;opacity:0.8;">
            Data Science & AI Research
            <br>University of Calgary
        </div>
        <div style="margin-top:12px;">
            <a href="https://www.linkedin.com/in/didem-toredi/"
               target="_blank">LinkedIn</a>
            &nbsp; · &nbsp;
            <a href="https://github.com/didemtoredi"
               target="_blank">GitHub</a>
        </div>
    </div>
    """, unsafe_allow_html=True)
