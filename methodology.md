Project Health Reporting Framework (RAG Methodology)

This document establishes the standardized framework utilized by the Professional Services PMO and the automated AI Reporting Agent to determine the RAG (Red / Amber / Green) status across enterprise software implementation projects. 

1. Executive Summary
The goal of this methodology is to eliminate manual tracking overhead while maintaining an objective, high-integrity assessment of project delivery. This framework uses a hybrid evaluation engine:
1. Quantitative Baseline Scopes (Programmatic metrics calculations).
2. Qualitative Context Parsing (AI semantic analysis of team updates, client blockers, and sentiment log data).


2. RAG Derivation Matrix

The project status is calculated by evaluating five key cross-functional indicators. 

Health Indicator | Green (Healthy) | Amber (At Risk) | Red (Critical)
Schedule Slippage: Green = Baseline variance <= 5% or ahead of schedule; Amber = Baseline variance between 6% - 15%; Red = Baseline variance > 15%, or critical path slips.
Milestone Health: Green = All major target milestones tracking to dates; Amber = 1 major milestone delayed < 2 business weeks; Red = Critical milestone missed, or delayed > 2 weeks.
Task Allocation: Green = Minimal tasks remaining "Not Started" past baseline; Amber = Volume of "Not Started" tasks causing risk profile creep; Red = Major downstream phases stalled due to dependency blockages.
Blockers & Dependencies: Green = No active blockers, or minor blocks with clear mitigation path; Amber = Active blockers requiring external team alignment; Red = Open, unmitigated blockers stalling work with no resolution path.
Stakeholder Sentiment: Green = Positive or neutral feedback, constructive partnership; Amber = Signs of communication gaps or creeping project scope; Red = Explicit escalations raised, negative relationship sentiment.


3. Core Engine Logic & Directives

The Automatic Override Rule
To guarantee accurate executive visibility, the system enforces a strict downward override:
If any single indicator is flagged as Red, the overall project status automatically defaults to RED or AMBER, regardless of how well other parameters are performing. (For example, a project with perfect financials but a missed critical path milestone cannot be marked Green).

Handling Messy, Incomplete, and UNPARSEABLE Data
System migration logs, external project tracking engines, and spreadsheets frequently drop metrics or output system faults (such as Smartsheet's UNPARSEABLE string). To manage this gracefully, the reporting pipeline uses the following fallback strategy:

1. Programmatic Cleansing: The script replaces raw text exceptions and unparseable strings with null placeholders, isolating the code from fatal runtime errors.
2. Contextual Proxy Inferences: When primary variances (like exact target milestones) are unparseable, the AI Core shifts focus to evaluate secondary structural indicators:
   - Macro progress metrics (% Complete relative to current Project Stage).
   - Volumetric distribution of work arrays (Not Started vs. In Progress task counts).
   - Semantic interpretation of chronological comment fields to capture explicit mentions of scope delays.


4. Operational Best Practices
- Reporting Cadence: The reporting agent runs on a scheduled automated workflow loop every Friday at 16:00 local time.
- Continuous Adjustment: Threshold metrics should be reviewed quarterly by the PMO leadership team to match evolving service level agreements (SLAs).