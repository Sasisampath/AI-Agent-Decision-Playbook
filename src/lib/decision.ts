/** JazzHQ educational interpretation; deterministic, auditable and deliberately conservative. */
export type Choice = 'yes' | 'no' | 'unsure';
export type Risk = 'low' | 'medium' | 'high';
export type Answers = { known: Choice; single: Choice; tools: Choice; investigate: Choice; risk: Risk; approval: Choice };
export type Path = 'prompt' | 'workflow' | 'agent';
export type Decision = { path: Path; title: string; why: string[]; start: string; risks: string[]; note: string };
export const DEFAULT_ANSWERS: Answers = { known:'yes',single:'yes',tools:'no',investigate:'no',risk:'low',approval:'no' };
export function decide(a: Answers): Decision {
  const dynamic = a.investigate === 'yes';
  const simple = a.single === 'yes' && a.tools === 'no' && !dynamic;
  let path: Path = simple ? 'prompt' : dynamic && a.known === 'no' && a.single === 'no' && a.tools === 'yes' ? 'agent' : 'workflow';
  const why: string[] = [];
  if(path === 'prompt') why.push('One model response can address the task without tool calls or autonomous investigation.');
  if(path === 'workflow') {
    if(a.known === 'yes') why.push('The task has known steps that can be orchestrated with predefined code paths.');
    if(a.tools === 'yes') why.push('External tools can be invoked through explicit, scoped steps without an agent deciding the sequence.');
    if(a.investigate === 'yes' && a.known !== 'no') why.push('Although investigation may be useful, known steps are a reason to try a structured workflow first.');
    if(dynamic && a.tools !== 'yes') why.push('Tool requirements are not established; clarify evidence access before adding dynamic tool choice.');
    if(a.known === 'unsure') why.push('Uncertain steps do not yet justify autonomy; map and test the process first.');
    if(a.single === 'no') why.push('The task appears to require more than one model response.');
  }
  if(path === 'agent') why.push('The task requires choosing what to investigate next, and the steps cannot be fully specified in advance.');
  if (!why.length) why.push('The inputs do not yet support a single self-contained prompt or a need for dynamic autonomy; map a controlled workflow first.');
  const risks = [path === 'agent' ? 'Bound tool access, iteration limits, audit trails and recovery after failed actions.' : path === 'workflow' ? 'Validate each stage, enforce schemas and handle failed tool calls.' : 'Check output quality, handling of sensitive inputs and escalation for uncertain responses.'];
  if(a.risk === 'high') risks.push('Consequential errors require explicit human oversight, staged rollout and strong evaluation.');
  if(a.risk === 'medium') risks.push('Use a review or rollback checkpoint for decisions with material downstream effects.');
  if(a.approval === 'yes') risks.push('Require approval before consequential actions; a recommended architecture never grants execution authority.');
  if(a.approval === 'unsure') risks.push('Clarify which actions need approval before allowing any write or external action.');
  if(a.tools === 'unsure') risks.push('Determine whether tools are actually needed before adding integrations.');
  if(a.investigate === 'unsure' || a.known === 'unsure' || a.single === 'unsure') risks.push('Resolve unanswered requirements with a manual pilot before increasing autonomy.');
  const titles: Record<Path,string> = { prompt:'Start with a simple prompt',workflow:'Build a predefined workflow',agent:'Consider an agent — with safeguards' };
  const starts: Record<Path,string> = { prompt:'Prototype one constrained prompt, include representative inputs and a clear output format, then evaluate accuracy.',workflow:'Write the fixed sequence as a diagram, add each model or tool step separately, and test failures at every boundary.',agent:'First benchmark a fixed workflow. If it cannot handle dynamic investigation, pilot a bounded, read-only agent with approval gates.' };
  if (path === 'agent' && a.risk === 'high') why.push('High-impact outcomes do not rule out agents, but require stricter limits and review before deployment.');
  return {path,title:titles[path],why,start:starts[path],risks,note:'Educational guidance based on your choices, not a definitive architecture, compliance or safety assessment.'};
}
