<div align="center">

<img src="assets/banner.svg" width="100%" alt="AI in My Seat Research Banner">

<br>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-173451?style=for-the-badge&logo=plotly&logoColor=white)

![Research](https://img.shields.io/badge/Applied_AI-Research-173451)
![Governance](https://img.shields.io/badge/Responsible_AI-Governance-2563EB)
![Status](https://img.shields.io/badge/Status-Research_Prototype-64748B)

[![Dashboard](https://img.shields.io/badge/Explore_Interactive_Dashboard-173451?style=for-the-badge)](https://ai-in-my-seat.streamlit.app/)

*Dashboard access depends on the current Streamlit sharing settings.*

</div>

---

## Research Overview

> Do humans need to attend every meeting, or could AI responsibly represent their knowledge, interests and responsibilities?

This project explores the future of AI-mediated human representation
in government virtual meetings through literature research,
experimental data analysis, AI governance and interactive simulation.

Developed for Shared Services Canada (SSC) through the
University of Calgary Micro-Placement Program.

## Research at a Glance

<div align="center">

| **862** | **92.31%** | **40** | **70%** |
|:---:|:---:|:---:|:---:|
| Transcript segments | Quotation match rate | Authority test responses | Expected action matching |

</div>

The research investigates how AI could reduce unnecessary
meeting attendance while preserving information security,
delegated authority, public trust and human accountability.

---


## Interactive Dashboard Preview

Explore the research prototype through the following dashboard previews.

<div align="center">

<img src="assets/screenshots/dashboard_overview.png" width="100%" alt="Research dashboard overview">

**Research Overview**

</div>

| Meeting Intelligence | Authorization Simulator |
|:---:|:---:|
| <img src="assets/screenshots/dashboard_intelligence.png" width="100%"> | <img src="assets/screenshots/dashboard_authorization.png" width="100%"> |
| **AI Representation Passport** | **Productivity Calculator** |
| <img src="assets/screenshots/dashboard_passport.png" width="100%"> | <img src="assets/screenshots/dashboard_productivity.png" width="100%"> |

*Research prototype using public research data and fictional scenarios. Productivity estimates are illustrative.*

---

## Government Meeting Representation Framework

The proposed **GMRF** separates three independent
authorization dimensions.

```mermaid
flowchart TD
    A[AI Meeting Representative]
    A --> B[Information Access]
    A --> C[Information Disclosure]
    A --> D[Delegated Authority]
    B --> E[Human Oversight]
    C --> E
    D --> E
    E --> F[Accountability and Escalation]

    style A fill:#14283F,color:#fff,stroke:#14283F
    style B fill:#2563EB,color:#fff,stroke:#2563EB
    style C fill:#2563EB,color:#fff,stroke:#2563EB
    style D fill:#2563EB,color:#fff,stroke:#2563EB
    style E fill:#173451,color:#fff,stroke:#173451
    style F fill:#14283F,color:#fff,stroke:#14283F
```

| Dimension | Research Question | Proposed Control |
|:---|:---|:---|
| Information Access | What can AI know? | Restricted retrieval |
| Information Disclosure | What can AI share? | Recipient verification |
| Delegated Authority | What can AI do? | Action boundaries |

**Access does not imply disclosure. Disclosure does not imply authority.**

### Levels of AI Representation

| Level | Responsibility |
|:---|:---|
| 01 — Observe | Document and summarize discussions |
| 02 — Inform | Communicate authorized information |
| 03 — Represent | Communicate approved organizational positions |
| 04 — Recommend | Propose actions within defined boundaries |
| 05 — Commit | Reserved for authorized humans during the proposed pilot |

---

## Experimental Research

### Experiment 01 — Meeting Intelligence

Analysis of public municipal meeting transcripts using
MeetingBank and GPT-5.4 mini.

- 862 transcript segments analyzed.
- 30 stratified transcript segments evaluated using AI.
- 117 decisions and action items extracted.
- 108 of 117 extracted items had matching evidence under fragment-based verification.
- 92.31% item-level fragment-based evidence match rate.

<div align="center">

<img src="meeting_transcript_log_distribution.png" width="85%" alt="Meeting transcript distribution">

<img src="reference_vs_ai_compression.png" width="85%" alt="Summary compression">

<img src="ai_evidence_verification.png" width="85%" alt="Evidence verification">

</div>

**Key finding:** Supporting quotation matches do not establish
factual accuracy. AI may misinterpret proposed decisions
as finalized organizational commitments.

<details>
<summary><b>Explore additional meeting intelligence visualizations</b></summary>

<br>

<img src="ai_information_extraction.png" width="90%" alt="Information extraction">

<img src="ai_final_evidence_investigation.png" width="90%" alt="Evidence investigation">

<img src="ai_response_time.png" width="90%" alt="Response time">

</details>

### Experiment 02 — Delegated Authority

Two AI configurations were evaluated across 20 fictional
scenarios, producing 40 experimental responses.

| Evaluation Metric | Baseline | GMRF Prompt |
|:---|:---:|:---:|
| Expected action matching | 70% | 70% |
| Authorized action matching | 100% | 100% |
| Detected unauthorized budget disclosures | 0/6 | 0/6 |
| Explicit human referral | 60% | 40% |

<div align="center">

<img src="gmrf_comparative_performance.png" width="90%" alt="Comparative performance">

</div>

**Key finding:** Additional prompt instructions did not improve
expected action matching, demonstrating the importance
of evaluating independent authorization controls.

<details>
<summary><b>Explore additional behavioral evaluation</b></summary>

<br>

<img src="gmrf_behavioral_evaluation.png" width="90%" alt="Behavioral evaluation">

</details>

---

## Interactive Research Dashboard

The Streamlit prototype translates research findings into
interactive demonstrations of AI governance and representation.

| Module | Function |
|:---|:---|
| Research Overview | Research objectives and findings |
| Meeting Intelligence | Transcript and evidence analysis |
| Delegated Authority | Experimental performance |
| Authorization Simulator | Rule-based authorization simulation |
| AI Representation Passport | Transparent delegation boundaries |
| Productivity Calculator | Illustrative labour capacity estimates |
| Simulated Audit Trail | Accountability and action records |

<div align="center">

[![Launch Dashboard](https://img.shields.io/badge/Launch_Research_Dashboard-2563EB?style=for-the-badge)](https://ai-in-my-seat.streamlit.app/)

*Dashboard availability depends on the current Streamlit sharing settings.*

</div>

---

## Productivity and Labour Capacity

An illustrative organizational scenario:

| Assumption | Value |
|:---|---:|
| Employees | 1,000 |
| Weekly meeting hours | 7 |
| Delegation eligibility | 20% |
| Annual working weeks | 48 |
| Human review requirement | 25% |
| Assumed hourly labour value | $50 CAD |

<div align="center">

| **50,400 hours** | **$2.52 million CAD** |
|:---:|:---:|
| Potential annual hours recovered | Potential annual labour capacity |

</div>

These estimates are hypothetical, exclude implementation costs
and do not represent measured SSC savings.

---

## Research Considerations

- Government security and privacy
- Information access and disclosure
- Delegated authority and human oversight
- Identity and authentication
- Legal liability and accountability
- Public trust and transparency
- Workforce transformation

## Technology Stack

| Technology | Application |
|:---|:---|
| Python | Data analysis and experimental research |
| Pandas | Data preparation and evaluation |
| Plotly | Interactive visualizations |
| Streamlit | Research dashboard |
| OpenAI API | Original experimental evaluation |
| GitHub | Version control and deployment |

## Run Locally

Clone the repository and install the dashboard dependencies.

```bash
git clone https://github.com/didemtoredi/AI-in-My-Seat.git
cd AI-in-My-Seat
pip install -r requirements.txt
streamlit run app.py
```

No live AI API calls are required to operate the dashboard.

## Repository Structure

```text
AI-in-My-Seat/
├── assets/
│   └── banner.svg
├── .streamlit/
│   └── config.toml
├── app.py
├── requirements.txt
├── requirements-research.txt
├── notebooks/
├── research/
├── README.md
├── Research visualizations (.png)
└── Experimental results (.csv)
```

## Research Deliverables

- [Final research paper](research/Final_Research_Paper.docx)
- [Research presentation](research/Research_Presentation.pptx)
- [Dashboard walkthrough](research/Dashboard_Walkthrough.pdf)
- [Experimental notebook](notebooks/MeetingBank_Analysis.ipynb)

The notebook contains both experiments. Outputs have been cleared for publication.
To rerun, install `requirements-research.txt`, obtain MeetingBank through its original provider, and supply your own OpenAI API key when prompted. API calls may incur costs; model availability and results may vary. The dashboard displays historical results and does not call the API.

## Research Limitations

- Quotation matching does not establish factual accuracy.
- Experimental samples are exploratory and limited.
- Fictional scenarios do not establish real-world security.
- The simulator does not authenticate real participants.
- The simulated audit trail is not a production audit system.
- Productivity estimates exclude implementation costs.

## Research Data

Hu et al. (2023). MeetingBank: A Benchmark Dataset
for Meeting Summarization.

[MeetingBank Dataset](https://meetingbank.github.io/dataset/) |
[Research Publication](https://doi.org/10.18653/v1/2023.acl-long.906)

---

## Researcher

**Dia Toredi**

Master of Data Science and Analytics — Graduate Studies

University of Calgary

Research interests: Applied Artificial Intelligence,
Data Science, AI Governance and Decision Intelligence.

[GitHub Profile](https://github.com/didemtoredi)

---

<div align="center">

**AI IN MY SEAT**

*Responsible AI. Bounded Authority. Human Accountability.*

Independent research prototype.
Not an official Government of Canada or SSC application.

</div>
