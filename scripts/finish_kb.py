import os,json,pathlib,csv,hashlib,zipfile,shutil
from collections import Counter
P=pathlib.Path(r'D:\知识库\my-agent\distill-20261207')
O=pathlib.Path('outputs/design-history-kb'); C=O/'core'; C.mkdir(exist_ok=True)
blocks={d['id']:d for d in map(json.loads,(P/'sources/2026-design-history-ch21-weimar-germany/blocks.jsonl').read_text(encoding='utf-8').splitlines())}
sources=[
 {'id':'S1','kind':'二手研究章节','title':'维克多·马格林：《世界设计史》第2卷：一战至二战，王树良等译，南京：江苏凤凰美术出版社，2020，第21章，053–096页','locator':'本地raw.md及blocks.jsonl；逐条印刷页码待补','url':''},
 {'id':'S2','kind':'一手文献的数字转录译文','title':'Walter Gropius, Program of the State Bauhaus in Weimar (April 1919), German History in Documents and Images；网站注明转录本源自Hans Maria Wingler, Bauhaus, 1978, pp.31–33','url':'https://germanhistorydocs.org/en/weimar-germany-1918-1933/ghdi:document-4133','locator':'Source正文第1–5段'},
 {'id':'S3','kind':'机构研究网页','title':'Getty Research Institute, Principles and Curriculum','url':'https://www.getty.edu/research/exhibitions_events/exhibitions/bauhaus/new_artist/history/principles_curriculum/','locator':'课程说明正文及图版著录'},
 {'id':'S4','kind':'机构研究网页','title':'Bauhaus Kooperation, Preliminary course','url':'https://bauhauskooperation.de/en/knowledge/the-bauhaus/training/preliminary-course','locator':'三个课程分期条目'},
 {'id':'S5','kind':'机构研究网页','title':'Bauhaus-Archiv, Preliminary Course, Workshops and Bauhaus Diploma: What Made Training at the Bauhaus So Special?, 13 May 2025','url':'https://www.bauhaus.de/en/discover/article/preliminary-course-workshops-and-bauhaus-diploma/','locator':'课程结构及德绍转型正文'}]
for s in sources:s['accessed']='2026-12-07'
E={}
def ent(i,n,t):E[i]={'id':i,'label':n,'type':t}
for i,n,t in [('bauhaus','包豪斯','institution'),('gropius','格罗皮乌斯','person'),('itten','伊顿','person'),('moholy','莫霍利·纳吉','person'),('albers','阿尔伯斯／亚伯斯','person'),('muche','穆赫','person'),('klee','克利','person'),('kandinsky','康定斯基','person'),('marcks','马克斯','person'),('breuer','布劳耶','person'),('stolzl','斯托尔兹','person'),('bayer','拜耳','person'),('brandt','布兰德','person'),('jucker','尤克尔','person'),('wagenfeld','华根菲尔德','person'),('meyer','汉斯·迈耶','person'),('prelim','预备／基础课程','course'),('metal','金属工作室','institution'),('furniture','家具工作室','institution'),('weaving','纺织工作室','institution'),('architecture','建筑教学部门','institution'),('manifesto','1919年建校纲领','publication'),('dual','形式与工艺双导师制','concept'),('lab','批量生产范本实验室','concept'),('lamp','1924年合作台灯','work'),('vessel','几何茶具等器物','work')]:ent(i,n,t)
K=[];R=[]
def add(a,p,b,claim,block=None,s='S1',loc=None,stage=None):
 i=f'KU{len(K)+1:03d}'; evidence={'source_id':s,'locator':loc or block,'source_sha256':hashlib.sha256(blocks[block]['text'].encode()).hexdigest() if block else None}
 K.append({'id':i,'statement':claim,'subject':a,'predicate':p,'object':b,'context':stage,'evidence':[evidence],'review_method':'AI-assisted passage comparison','review_status':'source_supported_pending_human','confidence':'source-bounded'})
 R.append({'id':f'R{len(R)+1:03d}','subject':a,'predicate':p,'object':b,'claim_id':i,'evidence':evidence,'context':stage,'status':'source_supported_pending_human'})
add('gropius','directed','bauhaus','格罗皮乌斯1919年担任魏玛包豪斯校长。','S0059')
add('bauhaus','adopted','dual','魏玛包豪斯各工作室配置形式导师和工艺导师。','S0059')
add('itten','taught','prelim','伊顿受聘教授基础课程。','S0065')
add('gropius','appointed','itten','格罗皮乌斯聘请伊顿承担基础课程。','S0065')
ent('specialist','专业工作室','institution')
add('prelim','prepared_for','specialist','基础课程为进入专业工作室打下基础。','S0065')
add('muche','assisted_teaching','prelim','穆赫协助伊顿教授基础课。','S0072')
add('klee','supplemented_teaching','prelim','克利的基础设计教学补充伊顿基础课程。','S0072')
add('muche','form_master_of','weaving','穆赫任编织工作室形式导师。','S0072')
add('marcks','taught_at','bauhaus','马克斯在包豪斯指导学生陶器制作。','S0071')
add('moholy','succeeded_in_teaching','itten','1923年莫霍利·纳吉接替伊顿的教学岗位。','S0076')
add('moholy','taught','prelim','莫霍利·纳吉接管基础课程。','S0077')
add('moholy','form_master_of','metal','莫霍利·纳吉任金属工作室形式导师。','S0077')
add('brandt','designed','vessel','布兰德参与设计以圆环、半球等几何形体构成的茶壶等器物。','S0077')
add('moholy','guided_design','vessel','莫霍利·纳吉的几何语言和教学关联于金属工作室器物设计。','S0077')
add('jucker','co_designed','lamp','尤克尔与华根菲尔德合作设计台灯。','S0078')
add('wagenfeld','co_designed','lamp','华根菲尔德与尤克尔合作设计台灯。','S0078')
add('lamp','used_language_of','moholy','该台灯采用莫霍利在金属器物中使用的几何设计语言。','S0078')
add('gropius','proposed','lab','格罗皮乌斯1926年将工作室界定为为批量生产创造范本的实验室。','S0125')
add('bauhaus','reoriented_workshops_to','lab','本章将德绍工作室的任务与工业产品范本开发联系起来。','S0125')
add('breuer','directed','furniture','德绍时期布劳耶主持家具工作室。','S0126')
add('stolzl','assisted_direction','weaving','斯托尔兹协助穆赫管理纺织工作室。','S0126')
add('bayer','taught_at','bauhaus','拜耳在包豪斯将相关工作室重心转向广告、展示与印刷。','S0126')
add('albers','co_taught','prelim','德绍时期阿尔伯斯与莫霍利共同承担基础课程。','S0126')
add('moholy','co_taught','prelim','德绍时期莫霍利与阿尔伯斯共同承担基础课程。','S0126')
add('meyer','directed','architecture','格罗皮乌斯1927年聘请汉斯·迈耶领导新建建筑教学部门。','S0126')
add('gropius','appointed','meyer','格罗皮乌斯聘请汉斯·迈耶承担建筑教学领导工作。','S0126')
add('manifesto','authored_by','gropius','1919年建校纲领署名格罗皮乌斯。',s='S2',loc='标题、署名及原始德文出处')
add('manifesto','advocated','dual','纲领主张消除艺术家与工匠的等级隔阂；双导师制是待比较的制度实践。',s='S2',loc='Source第4–5段',stage='此边仅表达规范目标与制度比较，不表示纲领原文已明确规定双导师岗位')
# 将目标和制度分开，避免以比较代替文献实际陈述。
ent('guild','艺术家与工匠共同体','concept'); K[-1]['object']='guild';R[-1]['object']='guild';K[-1]['statement']='1919年纲领倡导消除艺术家与工匠等级隔阂的新工匠共同体。';K[-1]['context']=None;R[-1]['context']=None
add('prelim','precedes','architecture','课程图将基础课置于进入更专门教学的外圈，建筑位于中心。',s='S3',loc='课程图说明及正文第1、5–7段',stage='课程图的规范结构；不代表1919年已开设建筑专业')
add('kandinsky','supplemented_teaching','prelim','康定斯基的专门理论教学补充基础课。',s='S3',loc='正文第2段')
add('albers','led_from_1928','prelim','机构资料均将1928年标为阿尔伯斯独立负责基础课的起点。',s='S4',loc='1928–1933课程条目',stage='终点年份有来源差异，未写入该关系')
K[-1]['evidence'].append({'source_id':'S5','locator':'正文基础课程段落，1928–1932表述'})
add('bauhaus','ended_dual_system','dual','馆方说明双导师分工在1925年迁往德绍后被放弃。',s='S5',loc='This division was abandoned段落')
add('bauhaus','industrial_training_goal','lab','德绍教学强调实际实验以及工业和商业的模型与原型开发。',s='S5',loc='Training at the Bauhaus Dessau段落')
# 本体规则：课程为明确新增类；原卡不改，关系仅作用于本专题命名空间。
schema={p:{'domain':sorted({E[r['subject']]['type'] for r in R if r['predicate']==p}),'range':sorted({E[r['object']]['type'] for r in R if r['predicate']==p})} for p in sorted({r['predicate'] for r in R})}
counts={'version':'v1.1-2026-12-07','knowledge_units':len(K),'entities':len(E),'relations':len(R),'source_documents':len(sources),'source_categories':{'二手研究章节':1,'一手文献数字转录译文':1,'机构研究网页':3},'core_relation_status':'source_supported_pending_human','manual_reviews_completed':0,'ai_passage_reviews':len(K),'candidate_cards':384,'rejected_legacy_claims':2}
for n,d in [('entities.json',list(E.values())),('knowledge_units.json',K),('relations.json',R),('sources.json',sources),('relation_schema.json',schema),('statistics.json',counts)]: (C/n).write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
with (C/'人工抽检表.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['知识元ID','断言','来源定位','抽检者','日期','结论（通过/修改/剔除）','说明'])
 for k in K:w.writerow([k['id'],k['statement'],'; '.join(e['source_id']+':'+e['locator'] for e in k['evidence']),'','','',''])
(C/'issues.json').write_text(json.dumps([
 {'id':'I1','kind':'legacy_unsupported','card':'idea-workshop-tension-ch21','claim':'紧张逼出观念与手艺协商','decision':'核心断言剔除该因果判断；保留来源所述背景差异，不声称已修改原库'},
 {'id':'I2','kind':'legacy_unsupported','card':'idea-bauhaus-lab-mass-production-ch21','claim':'可批量、可组合、可负担','decision':'核心断言仅保留范本实验室，不以住宅目标代证三项属性'},
 {'id':'I3','kind':'source_disagreement','topic':'预备课程学制','S3':'half-year','S5':'one-year','decision':'保留不同记载，需按时期与课程范围查校规；不生成统一时长事实'},
 {'id':'I4','kind':'source_disagreement','topic':'阿尔伯斯负责课程的终点','S4':'1933','S5':'1932','decision':'起点1928可并存支持，终点分别保留；不以学校存续年份代替任职年份'}],ensure_ascii=False,indent=2),encoding='utf-8')
assert all(r['subject'] in E and r['object'] in E for r in R)
assert len({k['id'] for k in K})==len(K)
print(counts)
