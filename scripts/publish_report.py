import pathlib,json,math,csv,zipfile,html,shutil
from collections import Counter
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,Image as RLImage
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
O=pathlib.Path('outputs/design-history-kb'); C=O/'core'; F=O/'figures'; F.mkdir(exist_ok=True)
load=lambda n:json.loads((C/n).read_text(encoding='utf-8'))
K=load('knowledge_units.json');R=load('relations.json');E={e['id']:e for e in load('entities.json')}; S=load('sources.json');N=load('statistics.json')
font=lambda n:ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc',n)
pred={'directed':'主持','taught':'教授','co_taught':'共同授课','form_master_of':'形式导师','succeeded_in_teaching':'接替教学','proposed':'提出','reoriented_workshops_to':'工作室目标','co_designed':'合作设计','used_language_of':'采用几何语言','designed':'设计','guided_design':'教学指导'}
def graph(name,title,pos,rids,sub):
 im=Image.new('RGB',(3000,1700),'white');d=ImageDraw.Draw(im);d.text((120,70),title,font=font(66),fill='#17364a');d.text((120,170),sub,font=font(34),fill='#546671')
 for no in rids:
  r=R[no-1];a,b=pos[r['subject']],pos[r['object']];dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
  boundary=min(240/abs(ux) if ux else 1e9,82/abs(uy) if uy else 1e9)
  x1,y1=a[0]+ux*(boundary+5),a[1]+uy*(boundary+5);x2,y2=b[0]-ux*(boundary+12),b[1]-uy*(boundary+12)
  d.line((x1,y1,x2,y2),fill='#668896',width=6);d.polygon([(x2,y2),(x2-ux*25+uy*13,y2-uy*25-ux*13),(x2-ux*25-uy*13,y2-uy*25+ux*13)],fill='#668896')
  label=pred.get(r['predicate'],r['predicate'])+' '+r['id'];mx,my=(x1+x2)/2,(y1+y2)/2;bb=d.textbbox((0,0),label,font=font(31));w=bb[2];d.rectangle((mx-w/2-7,my-27,mx+w/2+7,my+27),fill='white');d.text((mx,my),label,font=font(31),anchor='mm',fill='#243f50')
 for i,(x,y) in pos.items():
  d.rounded_rectangle((x-240,y-82,x+240,y+82),radius=22,fill='#e9f1f5',outline='#30566c',width=4);d.text((x,y),E[i]['label'],font=font(34),anchor='mm',fill='#17364a')
 d.text((120,1540),'箭头表示来源支持的断言；AI逐段复核，待人工抽检。版本 v1.1 / 2026-12-07',font=font(30),fill='#536874')
 im.save(F/name,dpi=(300,300))
graph('01-课程与导师.png','课程与导师：接替与共同授课须分别表达',{'itten':(400,420),'moholy':(400,850),'albers':(400,1260),'prelim':(1530,650),'metal':(2520,1150)},[3,10,11,12,23],'局部图1：人物、课程和工作室节点；R编号对应core/relations.json')
graph('02-教学与产品.png','教学与产品：从几何语言到批量生产范本',{'gropius':(440,380),'lab':(1560,380),'bauhaus':(2580,380),'moholy':(440,940),'lamp':(1560,940),'jucker':(2580,850),'wagenfeld':(2580,1270)},[18,19,15,16,17],'局部图2：仅展示R015—R019，不将生产目标等同于商业成功')
im=Image.new('RGB',(3000,1700),'white');d=ImageDraw.Draw(im);d.text((120,70),'来源差异：保留争议，不生成虚假的统一答案',font=font(64),fill='#17364a')
for y,title,a,b,note in [(330,'预备课程学制','Getty（S3）：半年','Bauhaus-Archiv（S5）：一年','需要核对时期、校规及“课程／基础阶段”的范围'),(940,'阿尔伯斯负责课程的终点','Kooperation（S4）：1933','Bauhaus-Archiv（S5）：1932','1928起点可共同支持；终点作为待核字段保留')]:
 d.text((150,y),title,font=font(49),fill='#17364a')
 for x,txt in [(150,a),(1600,b)]:d.rounded_rectangle((x,y+105,x+1230,y+280),radius=20,fill='#edf2f5',outline='#668896',width=3);d.text((x+50,y+160),txt,font=font(43),fill='#17364a')
 d.text((150,y+345),note,font=font(38),fill='#6b4f30')
d.text((150,1540),'局部关联图3：问题节点I3／I4；不计入33条已纳入的断言关系。',font=font(33),fill='#536874');im.save(F/'03-来源差异.png',dpi=(300,300))
# 报告严格使用四个一级模块，其余为模块内分节。
pages=[('1. 文献来源与数量',[
 ('p','本知识库聚焦“包豪斯设计教育的制度转型（1919—1933）：基础课程、工作室与工业产品范本”。研究对象是设计知识如何经由课程、导师和工作室进入器物生产，属于设计教育史与设计制度史。原魏玛德国章节的384张卡保留为候选背景集，本次另建具有稳定断言粒度的核心子库。'),
 ('h','1.1 来源清单与数量'),
 ('table',[['编号','性质与纳入数量','具体出处'],['S1','二手研究，1章','马格林《世界设计史》第2卷，第21章，2020，053—096页'],['S2','一手文献转录译文，1件','格罗皮乌斯《魏玛国立包豪斯纲领》，1919，GHDI数字转录'],['S3','机构研究网页，1篇','Getty Research Institute，Principles and Curriculum'],['S4','机构研究网页，1篇','Bauhaus Kooperation，Preliminary course'],['S5','机构研究网页，1篇','Bauhaus-Archiv，Preliminary Course, Workshops and Bauhaus Diploma，2025-05-13']]),
 ('p','共纳入5份来源：1章二手专著、1件一手文献的数字转录译文、3篇机构研究网页。S2按一手内容计算，但接触形态是数字转录的英文译文，未查看1919年原件。古籍、独立图像目录、付费数据库和原始档案影像的直接纳入数均为0。S3和S5中的图注仅用于理解教学制度，不把图像本身计为已检查的作品。访问日期统一为2026年12月7日。'),
 ('h','1.2 筛选边界'),
 ('p','核心断言须说明课程内容、教师职能、组织制度、设计方法或器物开发，并能定位至具体文本。纯艺术题材、无设计关联的政治事件、一般生平与宗教轶闻不进入核心层。背景候选集并未全量通过该边界验收，384张卡不等于384条有效核心知识。'),
 ('p','本次从来源中整理33条独立断言，建立28个实体节点与33条有出处的关系记录；原库两个解释过度的断言不纳入。章内切块不是独立文献，网页对同一史料的转述也不算独立一手史料。书目与可访问链接详见第4模块末。')]),
 ('2. 制作流程',[
 ('h','2.1 从采集到发布的完整链条'),
 ('p','来源登记 → OCR／文本预处理 → 编号切块 → 候选抽取 → 断言规范化 → 实体消歧 → 关系建模 → 来源逐段复核与纠偏 → 结构校验 → 冻结数据及统计 → 图谱与报告输出 → GitHub发布。原库正文保留raw.md、blocks.jsonl和manifest，专题版本另存core/，不覆盖原卡。'),
 ('table',[['环节','具体操作与留存成果'],['采集与预处理','沿用第21章319个编号块，补入4份在线来源，登记作者／机构、标题、日期、定位和URL。未将OCR数字噪声直接当事实。'],['提取与切分','将人物、课程、机构、作品和观念分为实体；将可检验的主语—谓词—宾语陈述分为KU001—KU033。'],['关系构建','每条关系绑定一个核心断言及来源定位。共同授课、接替授课、主持机构、提出主张分别建边。'],['纠偏与冲突','对照上下文复核33条断言，排除2条旧解释；记录2项来源差异，保留不确定字段。'],['入库与校验','检查ID唯一性、端点存在、来源合法性及类型约束；统计从JSON实时计算。'],['迭代与发布','v1.1冻结核心文件，保存复现脚本、数据与图；在GitHub保留提交历史，新增证据须重审受影响断言。']]),
 ('h','2.2 人机分工与工具'),
 ('p','本次由Codex执行资料检索、语义候选整理、逐段对照、脚本编写和报告起草；会话未暴露可核实的底层模型精确版本，因此不补写型号。Python负责结构校验、数量统计、CSV抽检表和图像生成；ReportLab用于PDF排版，Pillow用于高清子图。旧库各批次的AI型号无完整台账，不在报告中追认。'),
 ('p','AI复核仍可能误判语义；学生／研究者须实际阅读抽检表对应来源，记录姓名、日期、判断和纠正内容。人工抽检目前为0条，不能把33条AI辅助复核写成人工审核。本次附全部33条的可填写抽检表，并将其状态保留为“来源支持、待人工确认”。')]),
 ('3. 知识标准与分类体系',[
 ('h','3.1 粒度、著录与核验'),
 ('p','一条知识元是一项能独立核查的陈述，而不是整个人物传记或文件。实体节点仅代表陈述所涉及的对象，故本版33条知识元、28个实体和33条关系是三个不同口径。合作设计可形成两条设计者到作品的关系；它们共享同一事件依据，不解释为两次独立设计事件。'),
 ('table',[['记录','必备字段及规范'],['知识元','id、statement、subject、predicate、object、context、evidence、review_method、review_status'],['实体','id、label、type；保留中文别名，阿尔伯斯／亚伯斯统一为albers，历史拼写不覆盖'],['来源','source_id、文献性质、完整题名、URL、定位、访问日；S1补章页范围与块号'],['关系','relation_id、端点ID、谓词、claim_id、证据及状态；逆向检索不重复计边'],['核验','来源存在、语境相符、陈述强度不超过原文；网页共用机构资料不自动视为完全独立互证']]),
 ('p','核心使用person、institution、course、publication、concept、work六类实体。course是为本专题显式新增的类，用于区别课程与办学机构；concept表示制度或规范目标，work表示可识别的器物设计。原库15类契约仍保留在registry/；本专题使用独立命名空间和relation_schema.json，不宣称已无缝迁移原库全部类型。'),
 ('h','3.2 关系逻辑'),
 ('p','taught与co_taught分别表示授课及共同授课；succeeded_in_teaching表示教学岗位接替，不等于师承。directed表示主持机构，form_master_of限定形式导师岗位，assisted_direction表示协助管理。designed／co_designed表示作品设计，used_language_of表示来源明确描述的形式语言关联，不推广为所有作品均受影响。proposed表示提出观念，authored_by表示著述，prepared_for表示课程衔接。'),
 ('p','adopted／ended_dual_system分别表示制度采用与终止，属于不同阶段的关系，不因同一主客体而判为矛盾；context必须保存时期。来源分歧独立记录为issues，不生成任选其一的“统一事实”。共引和导航边保留在背景数据，既不计入本版33条关系，也不推断为因果、合作或师承。')]),
 ('4. 成果描述与有效性评估',[
 ('h','4.1 量化成果与版本口径'),
 ('table',[['指标','本版实测值','口径'],['直接来源','5份','1章专著＋1件史料转录＋3篇机构网页'],['核心知识元','33条','每条是一项独立可核查断言'],['实体节点','28个','六类；别名不另计节点'],['关系记录','33条','每条关联一个知识元与证据'],['背景候选卡','384张','原库第21章卡片，未全部纳入核心'],['已完成AI辅助复核','33条','逐段阅读；不等于人审'],['已完成人工抽检','0条','另附33条待填写记录'],['旧解释排除／来源差异','2条／2项','issues.json保留问题与处置']]),
 ('p','现有旧图谱的5,766张卡与7,313条边属于历史快照；该边数中仅17条标为formal，其余主要为导航及共引。初次全库扫描的6,010张卡是另一个时点的文件数。本版统计只使用冻结的core数据，避免把旧图谱和后续卡片增量混算。'),
 ('fig','01-课程与导师.png'),
 ('p','图1 课程与导师局部图。R003、R010、R011、R012、R023分别对应伊顿授课、教学接替、莫霍利授课及金属工作室职能、阿尔伯斯共同授课；接替与共同授课的历史含义不同。原图3000×1700像素，可单独用于纸面局部高清图。')]),
 ('',[
 ('h','4.2 教学制度与产品开发的关联'),
 ('fig','02-教学与产品.png'),
 ('p','图2 教学与产品局部图。来源S1的S0078说明尤克尔和华根菲尔德的合作台灯及其几何语言；S0125记录格罗皮乌斯在1926年将工作室解释为工业生产的范本实验室。图中R015—R019分别保留合作设计、语言关联与工作室目标，未增加无证据的商业成功判断。'),
 ('p','这一子图支持从具体产品反向查询教学方法，又能沿工作室目标查询设计制度。但“以工业生产为目标”不能自动等同于“已经实现批量生产”或“市场销售成功”。后两者须引入生产合同、产品目录、销量或公司档案另证。'),
 ('h','4.3 典型纠偏记录'),
 ('table',[['旧断言／问题','证据能支持的范围','本版处置'],['“紧张逼出观念与技艺协商”','S0071只记录导师背景差异、紧张及部分成功结果','排除因果机制判断，不用结果反推机制'],['“终极住宅要求可批量、可组合、可负担”','所附住宅目标引文不能同时证明三项属性','改为S0125明确记载的范本实验室任务'],['图谱有7,313条关系','旧图谱混有目录、主归属与共引','本版33条关系另表统计，旧数只作版本说明']]),
 ('p','上述改动作用于新建核心子库；原始卡片未被静默改写，因而可以追溯旧陈述和修订理由。两条问题来自针对性AI阅读，样本不是随机抽取，不能计算全库错误率或宣称幻觉率为零。')]),
 ('',[
 ('h','4.4 来源差异与知识发现'),
 ('fig','03-来源差异.png'),
 ('p','图3 来源差异关联图。S3称初学课程为半年，S5称基础阶段为一年；S4的阿尔伯斯条目分期终至1933，S5写为1932。这些差异是不同文本间可定位的问题，不宜直接称为任何一方错误。'),
 ('p','可检验的研究问题是：不同机构是否指向不同年份、不同“预备课程／基础阶段”或不同履职方式？后续应查各时期校规、课程表和任职档案。当前只将1928年作为两份机构资料共同支持的负责起点，终点保持来源限定。'),
 ('p','规范纲领与制度实践也能形成跨文本比较：1919年纲领主张艺术家与工匠共同体；S1描述魏玛的双导师组织及其背景紧张，S5说明迁至德绍后该分工被放弃，S1的1926年论述则强调生产范本。图谱揭示了“共同体目标—岗位组织—工业开发目标”可继续追问的路径，但没有证据证明它是单线、必然的历史进步。')]),
 ('',[
 ('h','4.5 有效性与人工核验安排'),
 ('p','本版已对全部33条核心断言进行AI辅助来源比较，结构检查覆盖ID、端点、来源和类型；这说明数据可检索、可定位并能暴露证据不足及文本差异。系统尚不能独立证成隐性师承、确定传播因果或代替学者判断。来源数量较少，网页之间可能存在共同资料基础；外部支持不自动等于独立印证。'),
 ('p','人工抽检表收录全部33条记录。建议先核查KU010（教学接替）、KU018（实验室目标）、KU023（共同授课）、KU028（共同体主张）、KU029（课程图规范）、KU031（负责起点）、KU032（制度终止），再从其余记录中抽取不同类型断言。审查者须打开来源、核对原文、填写日期与结论，发现问题后修改核心断言、重跑校验并记录版本。以上是待执行安排，不计入已完成成果。'),
 ('h','4.6 仓库、复现与参考文献'),
 ('p','GitHub：https://github.com/she454297/design-history-kb 。核心文件包括entities.json、knowledge_units.json、relations.json、sources.json、relation_schema.json、statistics.json和issues.json；人工抽检表为CSV。3张高清图为数据生成的局部关联图，不附软件操作截图。运行scripts/validate_core.py可复核数量与参照完整性；程序通过不代表历史真实性通过人工审核。'),
 ('p','[S1] 维克多·马格林：《世界设计史》第2卷：一战至二战，王树良等译，南京：江苏凤凰美术出版社，2020，第21章，053—096页。沿用原库书目；定位到块号，逐条印刷页码尚待对纸本补齐。'),
 ('p','[S2] Walter Gropius, Program of the State Bauhaus in Weimar (April 1919), German History in Documents and Images. 网页注明英文转录本据Hans Maria Wingler, Bauhaus, 1978, pp.31–33。https://germanhistorydocs.org/en/weimar-germany-1918-1933/ghdi:document-4133'),
 ('p','[S3] Getty Research Institute, Principles and Curriculum. https://www.getty.edu/research/exhibitions_events/exhibitions/bauhaus/new_artist/history/principles_curriculum/'),
 ('p','[S4] Bauhaus Kooperation, Preliminary course. https://bauhauskooperation.de/en/knowledge/the-bauhaus/training/preliminary-course'),
 ('p','[S5] Bauhaus-Archiv, Preliminary Course, Workshops and Bauhaus Diploma: What Made Training at the Bauhaus So Special?, 2025-05-13. https://www.bauhaus.de/en/discover/article/preliminary-course-workshops-and-bauhaus-diploma/'),
 ('p','S2—S5访问日期：2026-12-07。所有在线来源的内容摘要和记录均注明材料性质；未把后出的研究网页当作1919—1933年原始档案。')])]
pdfmetrics.registerFont(TTFont('CN',r'C:\Windows\Fonts\simsun.ttc',subfontIndex=0))
pdfmetrics.registerFont(TTFont('CNH',r'C:\Windows\Fonts\simhei.ttf'))
sty=ParagraphStyle('body',fontName='CN',fontSize=10.5,leading=17,spaceAfter=8,wordWrap='CJK')
hs=ParagraphStyle('head',fontName='CNH',fontSize=14,leading=21,spaceBefore=8,spaceAfter=9)
ts=ParagraphStyle('title',fontName='CNH',fontSize=20,leading=29,spaceAfter=16)
small=ParagraphStyle('small',parent=sty,fontSize=8.5,leading=13)
story=[];md=['# 设计史论知识库建设报告','\n专题：包豪斯设计教育的制度转型（1919—1933）\n','版本v1.1；人工抽检尚待执行，见第4模块。\n']
for idx,(heading,items) in enumerate(pages):
 if idx:story.append(PageBreak())
 if idx==0:story.extend([Paragraph('设计史论知识库建设报告',ts),Paragraph('包豪斯设计教育的制度转型（1919—1933）',hs),Paragraph('基础课程、工作室与工业产品范本　／　版本v1.1',sty)])
 if heading:story.append(Paragraph(heading,hs));md.append('\n## '+heading+'\n')
 for kind,v in items:
  if kind in ('p','h'):
   story.append(Paragraph(html.escape(v),hs if kind=='h' else sty));md.append(('### ' if kind=='h' else '')+v+'\n')
  elif kind=='table':
   data=[[Paragraph(html.escape(x),small) for x in row] for row in v];n=len(v[0]);widths=[95,120,280] if n==3 else [95,400]
   tab=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT');tab.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e7edf2')),('GRID',(0,0),(-1,-1),.4,colors.HexColor('#c6d0d6')),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]));story.extend([tab,Spacer(1,10)])
   md.append('\n'.join(['| '+' | '.join(row)+' |' for row in [v[0],['---']*n,*v[1:]]])+'\n')
  else:story.extend([RLImage(str(F/v),width=495,height=280.5),Spacer(1,8)]);md.append('!['+v+'](figures/'+v+')\n')
def footer(c,d):c.setFont('CN',8);c.setFillColor(colors.HexColor('#607581'));c.drawString(50,30,'设计史论专题知识库建设报告 / v1.1');c.drawRightString(545,30,str(d.page))
SimpleDocTemplate(str(O/'设计史论知识库建设报告.pdf'),pagesize=(595,842),rightMargin=50,leftMargin=50,topMargin=42,bottomMargin=48).build(story,onFirstPage=footer,onLaterPages=footer)
(O/'建设报告.md').write_text('\n'.join(md),encoding='utf-8')
print('Report and three figures generated')
