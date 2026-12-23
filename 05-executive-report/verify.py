from pathlib import Path
import pandas as pd
import json,re
from PIL import Image,ImageDraw,ImageFont
from math import isclose

base=Path(__file__).parent
model=json.loads((base/'Plan.SemanticModel/model.bim').read_text())['model']
def read_table(table):
    rows=table['partitions'][0]['source']['expression'][2:-4]
    values=[json.loads('['+r.strip().rstrip(',')[1:-1]+']') for r in rows]
    return pd.DataFrame(values,columns=[c['name'] for c in table['columns']])

tables={t['name']:read_table(t) for t in model['tables']}
facts=tables['Sales']
assert not facts.duplicated(['Month','Region']).any()
for rel in model['relationships']:
    key=rel['fromColumn']
    dimension=tables[rel['toTable']][rel['toColumn']]
    assert dimension.is_unique and set(facts[key])==set(dimension)

source=pd.read_csv(base.parent/'02-demand-planning/results/forecasts.csv')
source['Month']=source.month.str[:7]
expected=source.rename(columns={'region':'Region','Actual':'Observed','Growth adjusted':'Plan','Last year':'Seasonal'})
pd.testing.assert_frame_equal(facts,expected[facts.columns])
facts['Error']=(facts.Plan-facts.Observed).abs()
facts['Reference']=(facts.Seasonal-facts.Observed).abs()
def score(df):
    sales=df.Observed.sum()
    return [sales,df.Error.sum()/sales,df.Plan.sum()/sales-1,100*(df.Reference.sum()-df.Error.sum())/sales]
def by_region(df):
    return pd.DataFrame({k:score(g) for k,g in df.groupby('Region')},
                        index=['Sales','WAPE','Bias','Gain']).T.sort_values('WAPE',ascending=False)

regions=by_region(facts)
annual=[]
for k,subset in [('All',facts),*facts.groupby(facts.Month.str[:4])]:
    annual.append([k,*score(subset),int((by_region(subset).Gain<0).sum())])
pd.DataFrame(annual,columns=['Period','AUD m','WAPE','Bias','Gain pp','Markets behind']).to_csv(
    base/'reference.csv',index=False,float_format='%.7f')
print(annual)
assert isclose(annual[0][1],49203.8) and annual[0][-1]==2
assert abs(annual[0][2]-.03973362)<1e-7
names={t['name']:{f['name'] for f in t['columns']+t.get('measures',[])} for t in model['tables']}
visuals=list(base.glob('Plan.Report/definition/pages/*/visuals/*/visual.json'))
assert len(visuals)==8
for file in visuals:
    v=json.loads(file.read_text())
    for state in v['visual']['query']['queryState'].values():
        for field in state['projections']:
            obj=next(iter(field['field'].values()))
            assert obj['Property'] in names[obj['Expression']['SourceRef']['Entity']]

# Standalone static preview for the repository, rendered independently of Power BI.
img=Image.new('RGB',(1400,860),'#F3F5F7')
d=ImageDraw.Draw(img)
navy,teal,rust,grey,light='#102B43','#067865','#BD4A28','#456078','#DFE6EB'
def text(x,y,s,size=20,color=navy,bold=False,anchor='lm'):
    for name in (['arialbd.ttf','DejaVuSans-Bold.ttf'] if bold else ['arial.ttf','DejaVuSans.ttf']):
        try:
            font=ImageFont.truetype(name,size)
            break
        except OSError:
            font=ImageFont.load_default(size=size)
    d.text((x,y),s,fill=color,font=font,anchor=anchor)
d.rectangle((0,0,1400,106),fill=navy)
text(40,37,'Clothing retail  /  Forecast review',36,'white',True)
text(40,79,'Australia    •    Jan 2016 – Dec 2018    •    All eight markets',21,'#CEE1ED')
text(1350,53,'STATIC PREVIEW',18,'#ADEACD',True,'rm')
_,sales,wape,bias,gain,behind=annual[0]
for i,(title,value) in enumerate([('Turnover · AUD millions',f'{sales:,.1f}'),('Weighted error',f'{wape:.2%}'),('Forecast bias',f'{bias:+.2%}'),('Behind seasonal benchmark',f'{behind} of 8')]):
    x=36+335*i
    d.rectangle((x,130,x+317,245),fill='white')
    text(x+15,159,title,20,grey)
    text(x+15,207,value,37,navy if i<3 else rust,True)
d.rectangle((36,269,1358,511),fill='white')
text(55,298,'Monthly turnover  /  AUD millions',23,navy,True)
for name,x,color in [('Actual',1010,navy),('Forecast',1160,teal)]:
    d.line((x,300,x+38,300),fill=color,width=5)
    text(x+50,300,name,18,color,True)
monthly=facts.groupby('Month')[['Observed','Plan']].sum()
def point(i,v):return (132+34*i,460-(v-900)/10)
for v in [1000,1500,2000]:
    y=point(0,v)[1]
    text(114,y,f'{v:,}',16,grey,False,'rm')
    d.line((132,y,1322,y),fill=light)
for col,color in [('Observed',navy),('Plan',teal)]:
    pts=[point(i,v) for i,v in enumerate(monthly[col])]
    d.line(pts,fill=color,width=4)
    if col=='Plan':
        for x,y in pts:d.ellipse((x-3,y-3,x+3,y+3),fill=color)
for i in [0,6,12,18,24,30,35]:
    text(point(i,0)[0],484,monthly.index[i],16,grey,False,'mm')
d.rectangle((36,531,1358,810),fill='white')
text(54,560,'Where did the growth adjustment help?',23,navy,True)
for x,h in [(54,'Market'),(921,'WAPE'),(1102,'Bias'),(1322,'Gain vs seasonal')]:
    text(x,593,h,17,grey,True,'lm' if x==54 else 'rm')
for i,(name,r) in enumerate(regions.iterrows()):
    y=620+24*i
    text(54,y,name,18)
    color=teal if r.Gain>=0 else rust
    d.rectangle((372,y-6,372+3000*r.WAPE,y+6),fill=color)
    text(921,y,f'{r.WAPE:.2%}',18,navy,False,'rm')
    text(1102,y,f'{r.Bias:+.2%}',18,navy,False,'rm')
    text(1322,y,f'{r.Gain:+.2f} pp',18,color,True,'rm')
text(40,835,'Source: ABS Retail Trade, table 11   /   Positive gain means lower error. Red marks markets where the seasonal baseline wins.',18,grey)
img.save(base/'preview.png')
