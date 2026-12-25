export const registrationUrl='https://docs.google.com/forms/d/e/1FAIpQLScD_Y86bbMJ5cx5wabySzBBPX0wMALK0l253qtHp8VbASmTzA/viewform';
export const playbookUrl='/downloads/JazzHQ-AI-Agent-Decision-Playbook.pdf';
export const approaches=[
 {number:'01',id:'prompt',label:'Simple prompt',tag:'START HERE',description:'One focused model call that transforms an input into an answer.',best:'Generating content, classifying, extracting fields, summarising.',flexibility:'Focused',complexity:'Low relative setup',predictability:'Easier to bound with a schema',cost:'Usually fewer orchestration and model calls',risk:'Output errors and input handling',example:'Summarise 20 feedback comments.'},
 {number:'02',id:'workflow',label:'AI workflow',tag:'KNOWN STEPS',description:'Code defines the sequence; AI handles individual steps.',best:'Processing invoices, routine reports, reviews and routed tickets.',flexibility:'Adaptable within designed branches',complexity:'Moderate orchestration',predictability:'Explicit, testable paths',cost:'Can add calls and integrations',risk:'Data validation, integrations and failures',example:'Extract → check → approve → post.'},
 {number:'03',id:'agent',label:'AI agent',tag:'DYNAMIC PATH',description:'The model decides which steps and tools to use as it proceeds.',best:'Open-ended research, troubleshooting and investigation.',flexibility:'High within guardrails',complexity:'Higher operational burden',predictability:'Less predictable execution path',cost:'Potentially more calls and tool usage',risk:'Permission scope, loops and unexpected actions',example:'Investigate why sales fell this month.'}
];
export const questions=[
 {key:'known',label:'Are the task steps already known?',help:'Can you describe the order and branches before running it?'},
 {key:'single',label:'Can one model response solve the task?',help:'A single summarise, classify or extract operation may be sufficient.'},
 {key:'tools',label:'Does it require external tools?',help:'For example, reading a CRM, querying a database or updating a file.'},
 {key:'investigate',label:'Must the system decide what to investigate next?',help:'Is the next action unknown until previous results are seen?'},
 {key:'risk',label:'How costly would an incorrect action be?',help:'Think about financial, privacy, customer and operational impact.'},
 {key:'approval',label:'Is human approval needed before consequential actions?',help:'Especially for sending messages, making changes or moving money.'}
] as const;
export const scenarios=[
 {number:'01',type:'PROMPT',title:'Summarise customer feedback',summary:'Extract themes from a supplied set of comments.',why:'All relevant input is supplied and one constrained output can be reviewed.',change:'Move to a workflow if comments must be fetched, deduplicated, grouped and published on a schedule.'},
 {number:'02',type:'WORKFLOW',title:'Process incoming invoices',summary:'Extract data, check totals, flag mismatches, then request approval.',why:'Validations and approval paths are known before execution.',change:'An agent might help investigate unusual exceptions, but payment actions should stay behind explicit controls.'},
 {number:'03',type:'WORKFLOW',title:'Prepare weekly sales reports',summary:'Pull approved metrics, calculate trends and draft a summary.',why:'The collection and calculation sequence repeats predictably.',change:'Explore an agent only if it must dynamically pursue unexplained anomalies.'},
 {number:'04',type:'AGENT CANDIDATE',title:'Investigate declining sales',summary:'Form hypotheses, inspect segments and select follow-up questions.',why:'The next useful investigation can depend on previous findings.',change:'Use a workflow if the diagnostic questions are already known; require approval for any changes to live sales systems.'},
 {number:'05',type:'AGENT CANDIDATE',title:'Explore complex customer issues',summary:'Search evidence across permitted systems and adapt follow-up investigation.',why:'Evidence and next steps vary by case and may not follow a fixed route.',change:'Use routing plus fixed support flows for recurring cases; escalate sensitive account changes to people.'}
];
export const hiddenCosts=[
 {title:'Additional model calls',text:'Planning, tool decisions and revisions can multiply model interactions.'},
 {title:'Latency',text:'Every sequential call or tool round-trip can lengthen the user journey.'},
 {title:'Tool execution complexity',text:'Integrations require schemas, retries, limits and error handling.'},
 {title:'Unpredictable behaviour',text:'Dynamic paths can vary even for similar inputs, complicating quality assurance.'},
 {title:'Evaluation requirements',text:'Measure not only final answers, but intermediate actions, tool use and safety.'},
 {title:'Security and permissions',text:'Each new tool expands the boundary that must be reviewed and constrained.'},
 {title:'Maintenance and monitoring',text:'Changes to tools, prompts and data can break otherwise successful runs.'}
];
export const checklist=[
 {title:'Business objective',detail:'Write the task, owner, users and measurable outcome.'},
 {title:'Simplest viable solution',detail:'Confirm a prompt or fixed workflow cannot meet requirements first.'},
 {title:'Success criteria',detail:'Define quality, latency, reliability, budget and failure thresholds.'},
 {title:'Human approval',detail:'Identify and gate consequential or irreversible actions.'},
 {title:'Tool permissions',detail:'Use the minimum access required; separate read from write.'},
 {title:'Error recovery',detail:'Plan retries, timeouts, idempotency, rollback and escalation.'},
 {title:'Evaluation',detail:'Create representative normal, edge and adversarial cases.'},
 {title:'Operational cost',detail:'Track calls, tool usage, latency and support ownership.'}
];
export const faqs=[
 {q:'Does using tools automatically make something an agent?',a:'No. A fixed workflow can call tools in a predefined order. The key question is whether a model dynamically directs the process.'},
 {q:'Is a workflow always cheaper than an agent?',a:'Not universally. Actual costs depend on models, calls, tools, infrastructure and task success; compare them on your own use case.'},
 {q:'Can a simple prompt use retrieval?',a:'Yes. A one-shot question with relevant retrieved context may be enough; the presence of retrieval alone does not require agent autonomy.'},
 {q:'Should an agent ever be allowed to make changes?',a:'Only with carefully scoped permissions, appropriate approvals, observability, recovery and evaluation. Start read-only where feasible.'},
 {q:'Is this questionnaire an architecture certification?',a:'No. It is JazzHQ’s transparent educational interpretation of practical design trade-offs, not an audited system assessment.'}
];
export const sources=[
 {name:'Anthropic · Building effective agents',note:'Workflows vs agents; start with simplicity.',url:'https://www.anthropic.com/engineering/building-effective-agents'},
 {name:'OpenAI · A practical guide to building agents',note:'Model, tools, instructions and guardrails.',url:'https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/'},
 {name:'LangChain · Agents',note:'Tool-calling loops and orchestration terminology.',url:'https://docs.langchain.com/oss/python/langchain/agents'}
];
