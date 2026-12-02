# Report and rubric status

Main source: report_draft.tex. Author names and emails have been removed as required by the assignment. No recruitment, compensation, or approval information has been invented.

## Sections

The current report follows the seven rubric sections in order: Objective and Research Question; Proposed Solution; Literature Survey; Use of Artificial Intelligence; Data Collection; Results and Statistical Analysis; Discussion and Conclusion. It retains IEEE two-column formatting but removes the abstract and index terms. The hypotheses are under the objective; the interface, schedule, and response conditions are under Proposed Solution. The results explain each comparison in plain language. Table IV summarizes the hypotheses.

The literature survey discusses 12 relevant research papers. There are 14 references total: those papers, the original MDMT instrument document, and Holm's statistical-method paper. Bibliographic metadata was verified against publisher/author sources and Crossref. Four course readings are included: Deconstructed Trustee Theory; I Need Your Help... or Do I?; Does Performative Autonomy improve Situation Awareness in Highly Demanding Collaborative Tasks?; and Tact in Noncompliance. The 2024 performative-autonomy paper is distinct from the 2023 paper.

The Power of Advice was identified as Hanson et al. (2024), DOI 10.1145/3610977.3634942, on blame in moral advising. It is not included because the present study measures competence-related trust, not moral blame. Robots_Practising_Ruthless_Prioritization was not identified confidently from its course label; it was not guessed or counted. Why and How Robots Should Say No concerns refusal behavior; the survey uses the more directly relevant tact paper for that connection.

## Figures and build

Upload report_draft.tex plus these relative paths to Overleaf; select the file as main and compile with pdfLaTeX:
- figures/participant_task_interface.png
- figures/participant_apology_feedback.png
- results/Figure_Trust_Capacity_Over_Time_By_Condition.png

Figure 1 is an authentic two-panel demo capture (actual decision and trial-5 apology feedback). Figure 2 is the unchanged Capacity trajectory, with unpooled 95% confidence intervals and N=15. Tables I-III give timeline, Capacity descriptives, and primary behavioral comparisons. No JASP output-table screenshots are embedded.

## Data deliverables

submission_data/trialdata.csv contains all 240 submitted trial records. submission_data/questiondata.csv combines participant and questionnaire fields in 16 rows without recalculating scores. See its README and manifest for exact provenance. prepare_submission_data.py reproduces only this packaging step; it is not statistical analysis code. Original exports and JASP files remain untouched.

## Confirmed participation and consent

The project authors confirmed classroom recruitment, unpaid participation, one participation per person, and agreement through the on-screen consent form. These facts are now included in the report. No formal IRB approval or exemption is claimed. The report describes the implemented consent procedure and option to stop participation.

## Preserved statistical decisions

Overall N=16; mixed Capacity ANOVA N=15 complete cases. Behavioral Holm: reliance .049, accuracy .137, manual checking .541, RT .541. Only reliance survives this family correction. Trust corrections are separate. EarlyRecovery Levene p=.031 remains a caveat; Welch does not validate longitudinal effects. Workload was measured once. Nonsignificance is not equivalence. No new inferential analyses were run.

## Current report and submission package

Read project_report.pdf; edit report_draft.tex. The current IEEE-format report has seven pages including references. It follows the seven rubric sections, includes explanatory Results subsections and Table IV's hypothesis summary, and has no author names or emails. report_draft.pdf is an identical local build copy.

The local hri-project-submission.zip was refreshed on 2026-12-02 using the current report, experiment files, and existing submission data. Its README reflects the confirmed classroom participation and consent facts. The earlier review ZIP is obsolete. Neither ZIP nor participant-level CSV/JASP files is published to GitHub. Original data and statistical analyses are unchanged.
