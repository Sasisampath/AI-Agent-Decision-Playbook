from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,KeepTogether,Flowable
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT,TA_CENTER
from reportlab.lib.units import inch
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
import os
OUT='public/downloads/JazzHQ-AI-Agent-Decision-Playbook.pdf'
cream=colors.HexColor('#F7F6F2'); ink=colors.HexColor('#242424'); muted=colors.HexColor('#6A7077'); violet=colors.HexColor('#564EF0'); green=colors.HexColor('#14AE5D'); yellow=colors.HexColor('#F7CF66'); border=colors.HexColor('#E6E5EB'); red=colors.HexColor('#E5484D')
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
font_bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
if os.path.exists(font):pdfmetrics.registerFont(TTFont('JazzSans',font));pdfmetrics.registerFont(TTFont('JazzBold',font_bold))
else:font='Helvetica';font_bold='Helvetica-Bold'
REG='JazzSans' if 'JazzSans' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'
BOLD='JazzBold' if 'JazzBold' in pdfmetrics.getRegisteredFontNames() else 'Helvetica-Bold'
styles={
 'h1':ParagraphStyle('h1',fontName=BOLD,fontSize=28,leading=35,textColor=ink,spaceAfter=16),
 'h2':ParagraphStyle('h2',fontName=BOLD,fontSize=17,leading=23,textColor=ink,spaceAfter=9),
 'h3':ParagraphStyle('h3',fontName=BOLD,fontSize=10.7,leading=15,textColor=ink,spaceAfter=5),
 'body':ParagraphStyle('body',fontName=REG,fontSize=9,leading=15,textColor=muted,spaceAfter=8),
 'white':ParagraphStyle('white',fontName=BOLD,fontSize=9,leading=15,textColor=colors.white),
 'tiny':ParagraphStyle('tiny',fontName=REG,fontSize=7.8,leading=12,textColor=muted),
 'caption':ParagraphStyle('caption',fontName=BOLD,fontSize=8,leading=12,textColor=violet,spaceAfter=11),
 'table':ParagraphStyle('table',fontName=REG,fontSize=7.4,leading=11,textColor=ink),
 'tablebold':ParagraphStyle('tablebold',fontName=BOLD,fontSize=7.4,leading=11,textColor=ink),
}
P=lambda t,style='body':Paragraph(t,styles[style])
doc=SimpleDocTemplate(OUT,pagesize=(595.28,841.89),rightMargin=48,leftMargin=48,topMargin=59,bottomMargin=55,title='JazzHQ AI Agent Decision Playbook',author='JazzHQ',subject='Educational guide comparing simple AI prompts, predefined workflows and agents')
W=499.28
story=[]
def add(t,sty='body'):story.append(P(t,sty))
def line():story.append(Spacer(1,7))
def section(k,h):add(k.upper(),'caption');add(h,'h2')
def rules():
 story.append(P('<b>Decision rule:</b> One response + no tool autonomy -> start with a prompt. Otherwise, known steps -> fixed workflow. Unknown multi-step investigation plus required external tools -> consider a bounded agent.','body'))
class Flow(Flowable):
 def __init__(self):Flowable.__init__(self);self.width=W;self.height=270
 def draw(self):
  c=self.canv
  def rect(x,y,w,h,fill,stroke=border):c.setFillColor(fill);c.setStrokeColor(stroke);c.roundRect(x,y,w,h,8,fill=1,stroke=1)
  def label(x,y,txt,size=10,color=ink):c.setFillColor(color);c.setFont(BOLD,size);c.drawCentredString(x,y,txt)
  def arrow(x1,y1,x2,y2):c.setStrokeColor(colors.HexColor('#A9A3BB'));c.setLineWidth(1.5);c.line(x1,y1,x2,y2)
  rect(153,210,194,43,ink,ink);label(250,236,'One model response?',11,colors.white);label(250,222,'No dynamic tools?',8,colors.white)
  arrow(250,210,250,195);arrow(250,195,115,195);arrow(250,195,390,195);arrow(115,195,115,181);arrow(390,195,390,181)
  rect(24,135,183,46,colors.HexColor('#E5F7EA'),green);label(115,163,'YES: Simple prompt',10);label(115,147,'One constrained output',8)
  rect(292,135,183,46,colors.HexColor('#F0EEFF'),violet);label(383,163,'NO: Steps known?',10);label(383,147,'Check the task path',8)
  arrow(385,135,385,121);arrow(385,121,250,121);arrow(385,121,435,121);arrow(250,121,250,106);arrow(435,121,435,106)
  rect(135,60,224,46,colors.HexColor('#E5F7EA'),green);label(248,86,'YES: Workflow',10);label(248,70,'Predefined orchestration',8)
  rect(365,60,130,46,colors.HexColor('#FFF1DC'),red);label(430,86,'NO: Agent?',10);label(430,70,'Dynamic investigation',7)
  rect(22,0,475,38,colors.HexColor('#F9F8F6'));label(260,14,'Review approvals and permissions before consequential actions.',9)

def footer(canvas,doc):
 canvas.saveState();w,h=doc.pagesize;canvas.setStrokeColor(border);canvas.line(48,40,w-48,40);canvas.setFillColor(muted);canvas.setFont(REG,7.5);canvas.drawString(48,28,'JAZZHQ  /  ALL THAT JAZZ  /  EPISODE 03');canvas.drawRightString(w-48,28,f'{doc.page}  /  AI Agent Decision Playbook');canvas.restoreState()
# page 1
story.append(Spacer(1,35));add('ALL THAT JAZZ  /  EPISODE 03','caption');add('Do you really need<br/>an AI agent?','h1');add('Stop building agents for everything. Choose the simplest architecture that delivers the business outcome, then increase autonomy only when necessary.');story.append(Spacer(1,22))
section('01 / comparison','Three approaches. Different trade-offs.')
headers=['','Simple prompt','Predefined workflow','AI agent']
rows=[
 ['Best fit','Generate, extract, classify, summarise','Known steps and explicit rules','Dynamic planning and exploration'],
 ['Execution','One focused model response','Code defines execution order','Model selects next actions'],
 ['Flexibility','Focused within instructions','Designed branches','Adapts within safeguards'],
 ['Complexity','Lower setup','Integrations and validation','Tool controls and orchestration'],
 ['Predictability','Easier to bound','Explicit, testable paths','Variable execution paths'],
 ['Cost factors','Model call and review','More calls or tool steps','Repeated calls, tools, monitoring'],
 ['Risks','Output accuracy and privacy','Failures between steps','Unexpected actions, permissions, loops']]
data=[[P(c,'tablebold') for c in headers]]+[[P(c,'tablebold' if j==0 else 'table') for j,c in enumerate(row)] for row in rows]
t=Table(data,colWidths=[100,125,134,140],repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#EEEAFE')),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.45,border),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,cream]),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]));story.append(t)
line();add('Qualitative comparisons only. Actual quality, latency and cost depend on model, data, tools and task.','tiny');story.append(PageBreak())
# page 2
section('02 / decision tree','Start with the simplest viable path')
add('The flow below is a teaching simplification. The full decision should also consider access, uncertainty, operational risk and required approvals.');story.append(Spacer(1,12));story.append(Flow());story.append(Spacer(1,15));rules();section('03 / six questions','Ask before you architect')
for n,(q,desc) in enumerate([
 ('Are steps already known?','A fixed sequence is a strong reason to prefer a workflow.'),
 ('Can one model response solve it?','Avoid orchestration if one constrained call suffices.'),
 ('Are external tools necessary?','Tools do not automatically make a system an agent.'),
 ('Must the system choose what to investigate next?','Dynamic investigation is the strongest agent signal.'),
 ('What happens after an incorrect action?','High-impact tasks demand stricter oversight.'),
 ('Who approves consequential actions?','Keep irreversible or sensitive actions behind gates.')],1):
 add(f'<b>{n:02d}. {q}</b>  {desc}','body')
add('JazzHQ educational interpretation. Not an official architecture certification or risk assessment.','tiny');story.append(PageBreak())
# page 3
section('04 / practical business examples','What the right fit looks like')
examples=[
 ('CUSTOMER FEEDBACK','PROMPT','Summarise supplied comments in a defined output format.','Choose a workflow if you also need scheduled retrieval and publishing.'),
 ('INVOICES','WORKFLOW','Extract fields, validate totals, flag exceptions, then request approval.','An agent might investigate outliers; keep payments gated.'),
 ('WEEKLY SALES REPORT','WORKFLOW','Pull approved metrics, calculate trends, draft routine summary.','An agent may help follow open-ended anomalies.'),
 ('DECLINING SALES','AGENT CANDIDATE','Choose follow-up hypotheses based on prior findings.','Prefer fixed diagnostics when the investigation sequence is known.'),
 ('COMPLEX SUPPORT ISSUE','AGENT CANDIDATE','Investigate across permitted tools when evidence varies case to case.','Route common cases through rules; escalate sensitive actions.')]
for title,kind,why,change in examples:
 block=[P(f'{title}  /  {kind}','caption'),P(why),P('<b>When this may change:</b> '+change,'tiny'),Spacer(1,10)]
 story.append(KeepTogether(block))
section('05 / costs','Seven hidden costs to consider')
items=['Additional model calls','Latency','Tool execution and retry logic','Unpredictable execution paths','Evaluation of decisions and intermediate steps','Security and permissions','Monitoring, ownership and maintenance']
for i,x in enumerate(items,1):add(f'<b>{i:02d}.</b> {x}','body')
add('Run real pilot measurements rather than relying on universal benchmark claims.','tiny');story.append(PageBreak())
# page 4
section('06 / implementation review','Checklist for responsible delivery')
check=[('Business objective','Specify the user, problem, boundaries and accountable owner.'),('Simplest viable solution','Benchmark a prompt and fixed workflow before adding autonomy.'),('Success criteria','Set quality, failure, latency and cost thresholds.'),('Human approval','Review consequential messages, writes and financial changes.'),('Tool permissions','Use least-privilege permissions; distinguish read from write.'),('Error recovery','Plan timeouts, safe retries, rollback and escalation.'),('Evaluation','Test normal, edge, adversarial and tool-failure cases.'),('Operational cost','Budget model calls, tool use, observability and support.')]
for i,(name,desc) in enumerate(check,1):
 row=Table([[P('☐' if False else '[  ]','tablebold'),P(f'<b>{i:02d}  {name}</b><br/>{desc}','body')]],colWidths=[44,455]);row.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,-1),colors.white),('LINEBELOW',(0,0),(-1,-1),.5,border),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),8)]));story.append(row)
story.append(Spacer(1,24));section('07 / further reading','Primary references')
add('Anthropic - Building effective agents','h3');add('https://www.anthropic.com/engineering/building-effective-agents','tiny');add('OpenAI - A practical guide to building agents','h3');add('https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/','tiny');add('LangChain - Agents','h3');add('https://docs.langchain.com/oss/python/langchain/agents','tiny');story.append(Spacer(1,14));add('Register your interest in JazzClub and stay connected with future community updates.','body');add('https://docs.google.com/forms/d/e/1FAIpQLScD_Y86bbMJ5cx5wabySzBBPX0wMALK0l253qtHp8VbASmTzA/viewform','tiny')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT,os.path.getsize(OUT))
