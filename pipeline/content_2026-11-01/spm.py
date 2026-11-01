DATA = {
"3": {
 "aids": [
  "<b>Six objectives of activity planning: F-R-D-M-C-C</b> = <b>F</b>easibility assessment, <b>R</b>esource allocation, <b>D</b>etailed costing, <b>M</b>otivation, <b>C</b>o-ordination, <b>C</b>ontrol.",
  "<b>Forward pass = Maximum, Backward pass = Minimum</b>: ES of a node = the <i>largest</i> EF of its predecessors; LF of a node = the <i>smallest</i> LS of its successors. Float = LS &minus; ES (= LF &minus; EF). Critical path = float 0.",
  "<b>CPM = Certain times (one estimate, cost-time trade-off); PERT = Probable times (three estimates o, m, p).</b> PERT: t<sub>e</sub> = (o + 4m + p)/6, &sigma; = (p &minus; o)/6.",
  "<b>Risk exposure RE = probability &times; loss.</b> Rank by RE, not by probability alone.",
  "<b>Three ways to identify activities</b>: activity-based, product-based (PBS + PFD), hybrid."],
 "sketch": [
  "<b>Node box (10 s)</b>: draw a rectangle split into 2 rows and 3 columns: top row ES | duration | EF; bottom row LS | float | LF; write the activity name above.",
  "<b>Network (30 s)</b>: five node boxes A to E joined by arrows; thicken the critical path and write the total duration at the end.",
  "<b>Gantt bar (15 s)</b>: a week scale on top, one horizontal bar per task, a vertical 'today' line."],
 "answers": [
  ("List the objectives of activity planning. What are the different approaches used in identifying activities?", "9 marks",
   """<p><b>Activity planning</b> is the process of identifying the activities of a project, deciding their order, timing and resources, and producing a schedule that can be followed and controlled.</p>
<p><b>Objectives (six).</b> (1) <b>Feasibility assessment</b>: can the project be finished by the required date with the resources available? (2) <b>Resource allocation</b>: who works on which activity and when, without over-booking. (3) <b>Detailed costing</b>: once timing is known, cost per activity and per period can be found. (4) <b>Motivation</b>: staff work better with clear targets. (5) <b>Co-ordination</b> of staff and of this project with other projects that share people. (6) <b>Control</b>: the plan is the baseline against which progress is compared. Draw the six-box figure.</p>
<p><b>Approaches to identify activities</b> (the result is a Work Breakdown Structure).</p>
<p>(a) <b>Activity-based</b>: list all tasks to be done (analyse, design, code, test, install) and break each into smaller tasks, often from a checklist of a past project. Simple, but activities may be missed. (b) <b>Product-based</b>: first list the <b>products</b> (deliverables) in a Product Breakdown Structure, draw a Product Flow Diagram for their order, then add the activities needed to make each. Less chance of missing work (used in PRINCE2). (c) <b>Hybrid</b>: products at the upper levels of the WBS and activities at the lower levels; the most common in practice.</p>
<p>Close with a one-line example (online shopping app: modules as products, design / code / test as activities).</p>"""),
  ("Differentiate between CPM and PERT", "8-9 marks",
   """<p><b>CPM (Critical Path Method)</b> and <b>PERT (Programme Evaluation and Review Technique)</b> are network-based scheduling techniques that find the critical path and the shortest project duration. Both use the forward pass and backward pass; they differ in how activity times are treated.</p>
<table><tr><th>Point</th><th>CPM</th><th>PERT</th></tr>
<tr><td>Origin</td><td>DuPont and Remington Rand, 1957 (chemical plant projects)</td><td>US Navy, 1958 (Polaris missile)</td></tr>
<tr><td>Time estimate</td><td>One deterministic estimate</td><td>Three estimates: optimistic o, most likely m, pessimistic p</td></tr>
<tr><td>Nature</td><td>Deterministic (times are certain)</td><td>Probabilistic (times are uncertain)</td></tr>
<tr><td>Expected time</td><td>Given directly</td><td>t<sub>e</sub> = (o + 4m + p)/6; &sigma; = (p &minus; o)/6</td></tr>
<tr><td>Focus</td><td>Time-cost trade-off (crashing)</td><td>Time and the probability of meeting a deadline</td></tr>
<tr><td>Best for</td><td>Repetitive projects with known activities (construction)</td><td>New, research-type projects (software, R&amp;D)</td></tr>
<tr><td>Network</td><td>Activity-oriented (AOA)</td><td>Event-oriented</td></tr>
<tr><td>Result</td><td>Critical path, float, crash cost</td><td>Critical path, project variance, probability of completion</td></tr></table>
<p><b>Mini example (PERT).</b> o = 2, m = 4, p = 12 weeks: t<sub>e</sub> = (2 + 16 + 12)/6 = 5 weeks and &sigma; = 10/6 = 1.67 weeks. Add the t<sub>e</sub> on the critical path; Z = (T &minus; T<sub>E</sub>)/&sigma;<sub>project</sub> gives the probability of finishing by date T.</p>""")]
},
"4": {
 "aids": [
  "<b>Progress charts: Gantt = bars, Slip = lines drift apart, Ball = traffic-light dots, Kanban = columns of cards, Burn-down = remaining work falls.</b>",
  "<b>Earned value: EV over PV = SPI (schedule), EV over AC = CPI (cost). Below 1 is bad.</b> CV = EV &minus; AC; SV = EV &minus; PV; EAC = BAC / CPI.",
  "<b>Plan-Monitor-Control cycle: Plan, Execute, Monitor, Control, Re-plan</b> and around again.",
  "<b>RAG status</b>: red = needs management action, amber = at risk but recoverable, green = on target.",
  "<b>Change control order</b>: Request, Log, Impact analysis, CCB decision, Implement, Test, Check-in, Release. Name the <b>CCB</b> in every answer.",
  "<b>0/100 and 50/50 rules</b> turn 'started' work into percent complete."],
 "sketch": [
  "<b>Gantt with today line (20 s)</b>: four bars staggered on a week scale; a vertical dashed 'today' line; shade the finished part of each bar.",
  "<b>PMC cycle (20 s)</b>: a circle of four arrows labelled Plan, Execute, Monitor, Control with a small arrow from Control back to Plan.",
  "<b>EV chart (30 s)</b>: S-curves: PV (plan), EV (earned) below it, AC (actual) above EV; mark the status date and the gaps SV and CV."],
 "answers": [
  ("What are the techniques used in visualizing progress? Explain in detail", "7-9 marks",
   """<p><b>Why visualise.</b> Charts make progress, delays and problems visible to everyone at a glance and support quick decisions. The main techniques are:</p>
<p><b>1. Gantt chart.</b> Horizontal bars on a time scale for each task; the shaded part shows the completed work and a vertical <b>today line</b> shows where the project should be. Tasks left of the line that are not fully shaded are late. Good for schedules; weak at showing dependencies.</p>
<p><b>2. Slip chart.</b> A line for the planned dates and another for the current forecast against time; the more the lines drift apart (slip), the more the project is late. It shows <b>trends</b> in slippage.</p>
<p><b>3. Ball chart.</b> A table of milestones with their planned and actual dates; a ball (dot) marks each milestone and its colour shows status: <b>green</b> on time, <b>amber</b> slipping, <b>red</b> late.</p>
<p><b>4. Kanban board.</b> Columns (To do, In progress, Done) with cards for tasks; work-in-progress limits expose bottlenecks. Very common in agile teams.</p>
<p><b>5. Burn-down chart.</b> Remaining work against time with an ideal line; a team above the line is behind.</p>
<p><b>6. Project calendar and timeline.</b> Shows milestones, holidays and deadlines.</p>
<p><b>7. Earned value chart.</b> PV, EV and AC curves with SPI and CPI (EV/PV, EV/AC); shows schedule and cost status together.</p>
<p><b>8. Dashboards and RAG reports.</b> One page of key indicators with red-amber-green status.</p>
<p>Draw the Gantt chart with the today line and the slip chart; add a one-line use for each of the others.</p>"""),
  ("Explain the plan-monitor-control cycle with an example", "9 marks",
   """<p><b>Definition.</b> The plan-monitor-control cycle is the continuous loop by which a project is kept on target: the manager <b>plans</b> the work, <b>monitors</b> what is actually happening, and <b>controls</b> by acting on the differences, then <b>re-plans</b> and repeats.</p>
<p><b>Steps (draw the cycle).</b> (1) <b>Plan</b>: set scope, schedule, cost and quality targets and fix a baseline. (2) <b>Execute</b> the plan: the team does the work. (3) <b>Monitor</b>: collect progress data (timesheets, status reports, tools), measure it against the baseline (variance = actual &minus; plan) and report with RAG status or earned value. (4) <b>Control</b>: if there is a deviation, analyse the cause, choose a <b>corrective action</b> (add resources, reduce scope, extend time, change the process) and approve it through <b>change control</b>. (5) <b>Re-plan</b>: update the plan and baseline, and the cycle continues at the next checkpoint.</p>
<p><b>Types of control.</b> Feed-forward (before the work, prevent), concurrent (during the work) and feedback (after, correct).</p>
<p><b>Example.</b> A 24-week software project has a baseline with five milestones. At week 8 the status report shows the design milestone two weeks late and 15% over effort (<b>monitor</b>). The manager finds that requirements changed and moves two developers from a later module to design, and the client agrees to defer one feature (<b>control</b>). The schedule is re-baselined (<b>re-plan</b>) and the next review is set for week 12.</p>""")]
},
"5": {
 "aids": [
  "<b>Job characteristics: S-I-S-A-F</b> = Skill variety, task Identity, task Significance, Autonomy, Feedback. <b>MPS = [(SV + TI + TS) / 3] &times; Autonomy &times; Feedback</b>; if autonomy or feedback is zero, the score is zero.",
  "<b>Three of the five give 'experienced meaningfulness'</b> (SV, TI, TS); <b>autonomy</b> gives 'responsibility'; <b>feedback</b> gives 'knowledge of results'.",
  "<b>Leadership approaches: Trait, Behaviour, Situational</b> (born, taught, depends); styles: autocratic, democratic, laissez-faire.",
  "<b>Blake-Mouton grid</b> has two axes: concern for people and concern for production; 9,9 = team management is best.",
  "<b>Tuckman stages</b>: Forming, Storming, Norming, Performing, Adjourning.",
  "<b>Team communication paths</b> = n(n &minus; 1)/2: 5 people &rarr; 10, 9 people &rarr; 36."],
 "sketch": [
  "<b>JCM (30 s)</b>: three columns: left five core characteristics, middle three psychological states, right four outcomes (high motivation, performance, satisfaction, low absenteeism). Join with arrows.",
  "<b>Blake-Mouton (20 s)</b>: a square grid with 'concern for people' up and 'concern for production' across; mark the four corners and the centre (5,5)."],
 "answers": [
  ("Describe the Hackman-Oldham job characteristics model", "9 marks",
   """<p><b>Definition.</b> The Job Characteristics Model (Hackman and Oldham, 1975-1980) explains how the <b>design of a job</b> affects the motivation, satisfaction and performance of the person doing it. It is used in software projects to design roles that motivate developers.</p>
<p><b>Five core job characteristics.</b> (1) <b>Skill variety</b>: the range of skills the job needs. (2) <b>Task identity</b>: doing a whole, identifiable piece of work from start to finish. (3) <b>Task significance</b>: the impact of the work on others. (4) <b>Autonomy</b>: freedom in planning and doing the work. (5) <b>Feedback</b>: clear information about how well one is doing.</p>
<p><b>Critical psychological states.</b> Skill variety, task identity and task significance create <b>experienced meaningfulness</b> of the work; autonomy creates <b>experienced responsibility</b>; feedback gives <b>knowledge of results</b>.</p>
<p><b>Outcomes.</b> High internal motivation, high quality of performance, high job satisfaction, and low absenteeism and turnover. The effect is stronger for people with a high need for growth.</p>
<p><b>Motivating Potential Score.</b> MPS = [(SV + TI + TS) / 3] &times; Autonomy &times; Feedback. <i>Example:</i> a full-stack developer with SV 5, TI 6, TS 6, Autonomy 4, Feedback 3 scores (17/3) &times; 4 &times; 3 = 68; a manual test executor with 3, 4, 3, 2, 2 scores (10/3) &times; 2 &times; 2 = 13.3.</p>
<p><b>Job redesign</b> to raise the score: job enrichment, combining tasks, client contact, feedback channels, job rotation. Draw the three-column figure.</p>"""),
  ("What is leadership? Explain the different approaches of leadership", "9 marks",
   """<p><b>Leadership</b> is the ability to <b>influence and inspire a group</b> to work willingly towards a common goal. A leader sets direction and vision, motivates people and handles change; a manager mainly plans, organises and controls.</p>
<p><b>Approaches to leadership.</b></p>
<p>(1) <b>Trait approach</b>: leaders are born with qualities such as intelligence, confidence, integrity and drive. Criticism: traits do not guarantee success and can be learned. (2) <b>Behavioural approach</b>: leadership is what the leader <b>does</b>; the main models are the <b>Ohio State</b> studies (consideration and initiating structure) and the <b>Blake-Mouton managerial grid</b> (concern for people vs concern for production; the 9,9 team style is considered best). (3) <b>Situational / contingency approach</b>: the best style depends on the situation: <b>Fiedler's contingency model</b>, <b>Hersey-Blanchard</b> (telling, selling, participating, delegating according to follower maturity), <b>path-goal theory</b>. (4) <b>Transformational vs transactional</b>: transformational leaders inspire change through vision; transactional leaders use rewards and penalties.</p>
<p><b>Leadership styles.</b> <b>Autocratic</b> (leader decides alone: fast, low morale), <b>democratic</b> (group takes part: slower, high morale and ownership), <b>laissez-faire</b> (hands off: works for expert, self-driven teams).</p>
<p><b>In software projects</b> an experienced team on a routine task needs delegating; a new team on an unfamiliar technology needs more direction. Draw the grid and add a style table.</p>""")]
},
"6": {
 "aids": [
  "<b>ALM stages: P-D-T-D-O-F</b> = Plan, Develop, Test, Deploy, Operate, Feedback (the circle starts again with the feedback).",
  "<b>Azure DevOps services: B-R-P-T-A</b> = Boards, Repos, Pipelines, Test Plans, Artifacts.",
  "<b>Azure DevOps is the new name of TFS / VSTS</b>: Services = cloud, Server = on-premises (TFS renamed in 2019).",
  "<b>Visibility ways</b>: dashboards, Boards and queries, notifications and alerts, reports and analytics, wiki, pipeline status.",
  "<b>Agile metric reports</b>: burn-down, burn-up, velocity, cumulative flow, lead time and cycle time.",
  "<b>Four short-note words for tools</b>: Traceability, Visibility, Collaboration, Extensibility (T-V-C-E)."],
 "sketch": [
  "<b>ALM circle (20 s)</b>: a ring of six boxes Plan &rarr; Develop &rarr; Test &rarr; Deploy &rarr; Operate &rarr; Feedback with an arrow back to Plan; write 'traceability' in the middle.",
  "<b>Azure DevOps (15 s)</b>: five boxes in a row: Boards, Repos, Pipelines, Test Plans, Artifacts, with 'Azure DevOps' as a bar over them."],
 "answers": [
  ("Explain Application Lifecycle Management (ALM) and the ALM process with Azure DevOps", "5-7 marks",
   """<p><b>Definition.</b> Application Lifecycle Management is the <b>management of a software application from the first idea until it is retired</b>: requirements, design, development, testing, release, operation and maintenance. It joins people, processes and tools so that work is <b>traceable</b> from a requirement to the code, the test and the release.</p>
<p><b>Stages (draw the ring).</b> (1) <b>Plan</b>: ideas, requirements, backlog. (2) <b>Develop</b>: design and coding with version control. (3) <b>Test</b>: manual and automated tests. (4) <b>Deploy</b>: build and release through a pipeline. (5) <b>Operate</b>: run and monitor in production. (6) <b>Feedback</b>: crash reports and ratings become new backlog items; the cycle repeats.</p>
<p><b>Azure DevOps support.</b> <b>Azure Boards</b> (work items, backlogs, Kanban, sprints), <b>Azure Repos</b> (Git, pull requests), <b>Azure Pipelines</b> (CI/CD), <b>Azure Test Plans</b> (test management) and <b>Azure Artifacts</b> (package feeds). Dashboards and analytics give visibility, and links between work items, commits, builds and releases give traceability.</p>
<p><b>Benefits.</b> Better quality, faster delivery, fewer errors, full audit trail, better teamwork. <b>Example:</b> a food-delivery app: ideas become backlog items, developers push code to Git, the pipeline runs tests and releases, crash reports create bugs and stories.</p>"""),
  ("What is visibility in DevOps? What are the different ways to enable visibility in Azure DevOps?", "5-6 marks",
   """<p><b>Visibility</b> means that <b>everyone involved can see the current state of the work, the code, the builds and the releases</b> without asking. It builds trust, finds problems early and supports quick decisions.</p>
<p><b>Ways to enable visibility in Azure DevOps.</b></p>
<p>(1) <b>Dashboards</b>: widgets showing sprint burn-down, build status, test results and work items on one page, shared with the team and stakeholders. (2) <b>Azure Boards and queries</b>: Kanban boards, backlogs and sprint task boards show who is doing what and which work is blocked; saved queries and charts summarise it. (3) <b>Notifications and alerts</b>: e-mail or Teams / Slack messages when a build fails, a pull request is created or a work item changes. (4) <b>Reports and analytics</b>: velocity, cumulative flow, lead time and cycle time, test and pipeline analytics. (5) <b>Pipeline status</b> and release views, with status badges on the repository. (6) <b>Wiki and documentation</b> for shared knowledge. (7) <b>Linked work items</b> that connect requirement, code, build and release.</p>
<p>Draw a small dashboard with three tiles (build status, burn-down, test pass rate). <b>Benefit:</b> the team sees and fixes a failing build within minutes, and the manager sees progress without a meeting.</p>""")]
}
}
