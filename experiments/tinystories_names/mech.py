# Name recall in TinyStories-8M: behaviour, context test, head attribution, head ablation.
import torch, json, re, random, math, collections
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False); torch.manual_seed(0); random.seed(0)
tok=AutoTokenizer.from_pretrained('/tmp/ts/model')
m=AutoModelForCausalLM.from_pretrained('/tmp/ts/model',attn_implementation='eager').eval()
L,H,D=8,16,16
stories=[s.strip() for s in open('/tmp/ts/val_eval.txt').read().split('<|endoftext|>') if s.strip()]
NAMED=tok.encode(' named')[0]
NAMES=json.load(open('/tmp/ts/names.json'))['names']
S=[]  # per story: ids, name id, intro pos, list of t (next token = name)
for s in stories:
    ids=tok.encode(s)[:512]
    for j in range(len(ids)-1):
        if ids[j]==NAMED:
            nid=ids[j+1]
            if re.fullmatch(r' [A-Z][a-z]+',tok.decode([nid])):
                ts=[t for t in range(j+2,len(ids)-1) if ids[t+1]==nid]
                if ts: S.append(dict(ids=ids,nid=nid,intro=j+1,ts=ts))
            break
S=S[:300]
print('stories used',len(S),'cases',sum(len(x['ts']) for x in S))
# hooks
Z={}; ABL={}
def mk(l):
    def pre(mod,args):
        z=args[0]; Z[l]=z
        if l in ABL:
            z=z.clone()
            for h in ABL[l]: z[...,h*D:(h+1)*D]=MEAN[l][h*D:(h+1)*D]
            return (z,)
    return pre
for l in range(L): m.transformer.h[l].attn.attention.out_proj.register_forward_pre_hook(mk(l))
def run(ids,att=False):
    o=m(torch.tensor([ids]),output_attentions=att)
    return torch.log_softmax(o.logits[0].float(),-1),o
# mean z per layer over all positions (for mean-ablation)
acc=[torch.zeros(256) for _ in range(L)]; n=0
for x in S:
    run(x['ids']); n+=len(x['ids'])
    for l in range(L): acc[l]+=Z[l][0].sum(0)
MEAN=[a/n for a in acc]
# A + C: baseline behaviour, attention to name, direct logit attribution
WU=m.lm_head.weight; WUc=WU-WU.mean(0)
lp_name=[]; rank1=0; att_name=torch.zeros(L,H); dla=torch.zeros(L,H); att_prevtok=torch.zeros(L,H); cnt=0
ctrl_lp=[]  # log p of actual next token at non-name positions
for x in S:
    ids=x['ids']; lp,o=run(ids,att=True)
    namepos=[p for p in range(len(ids)) if ids[p]==x['nid']]
    tset=set(x['ts'])
    for t in range(x['intro']+1,len(ids)-1):
        if t not in tset and ids[t+1]!=x['nid']: ctrl_lp.append(lp[t,ids[t+1]].item())
    # final-layernorm scale at each position
    resid=o.hidden_states if False else None
    for t in x['ts']:
        lp_name.append(lp[t,x['nid']].item()); rank1+= int(lp[t].argmax().item()==x['nid'])
        prior=[p for p in namepos if p<=t]
        for l in range(L):
            a=o.attentions[l][0,:,t,:]  # H x T
            att_name[l]+=a[:,prior].sum(-1)
            Wo=m.transformer.h[l].attn.attention.out_proj.weight  # 256 x 256 (out x in)
            z=Z[l][0,t]
            for h in range(H):
                out=Wo[:,h*D:(h+1)*D]@z[h*D:(h+1)*D]
                dla[l,h]+=(out@WUc[x['nid']]).item()
        cnt+=1
att_name/=cnt; dla/=cnt
print('A baseline: mean log p(name)=%.3f  p(name) geo-mean=%.3f  top-1 rate=%.3f  (n=%d)'%(sum(lp_name)/cnt,math.exp(sum(lp_name)/cnt),rank1/cnt,cnt))
print('  control: mean log p(actual next token) at other positions=%.3f (n=%d)'%(sum(ctrl_lp)/len(ctrl_lp),len(ctrl_lp)))
# B: swap the name everywhere before t+1 for another name not in the story
sw_new=[];sw_old=[];sw_top=[]
for x in S:
    cand=[y for y in NAMES if y not in x['ids']]
    y=random.choice(cand)
    ids=[y if v==x['nid'] else v for v in x['ids']]
    lp,_=run(ids)
    for t in x['ts']:
        sw_new.append(lp[t,y].item()); sw_old.append(lp[t,x['nid']].item()); sw_top.append(int(lp[t].argmax().item()==y))
k=len(sw_new)
print('B swap: mean log p(new name)=%.3f  mean log p(old name)=%.3f  new name top-1 rate=%.3f'%(sum(sw_new)/k,sum(sw_old)/k,sum(sw_top)/k))
# rank heads
def show(T,title,k=8):
    v,i=T.flatten().topk(k); print(title,', '.join('L%dH%d=%.3f'%(j//H,j%H,vv) for vv,j in zip(v.tolist(),i.tolist())))
show(att_name,'C attention from t to earlier copies of the name (top 8):')
show(dla,'C direct push on the name logit (top 8):')
show(-dla,'C direct push AGAINST the name logit (top 8, sign flipped):',4)
torch.save(dict(att=att_name,dla=dla),'/tmp/ts/attr.pt')
# D: mean-ablate each head alone
base_name=sum(lp_name)/cnt; base_ctrl=sum(ctrl_lp)/len(ctrl_lp)
def eval_abl(abl):
    ABL.clear(); ABL.update(abl)
    a=[];c=[];top=0
    for x in S:
        lp,_=run(x['ids']); tset=set(x['ts'])
        for t in x['ts']: a.append(lp[t,x['nid']].item()); top+=int(lp[t].argmax().item()==x['nid'])
        for t in range(x['intro']+1,len(x['ids'])-1):
            if t not in tset and x['ids'][t+1]!=x['nid']: c.append(lp[t,x['ids'][t+1]].item())
    ABL.clear()
    return sum(a)/len(a)-base_name, sum(c)/len(c)-base_ctrl, top/len(a)
drop=torch.zeros(L,H); cdrop=torch.zeros(L,H)
for l in range(L):
    for h in range(H):
        d,c,_=eval_abl({l:[h]}); drop[l,h]=d; cdrop[l,h]=c
torch.save(dict(drop=drop,cdrop=cdrop),'/tmp/ts/abl.pt')
v,i=drop.flatten().topk(10,largest=False)
print('D single-head ablation, biggest falls in log p(name) [change in name | change in control]:')
for vv,j in zip(v.tolist(),i.tolist()): print('   L%dH%d  %.3f | %.3f'%(j//H,j%H,vv,cdrop.flatten()[j].item()))
print('   median head: name %.4f control %.4f'%(drop.median().item(),cdrop.median().item()))
# cumulative: ablate top-k heads by single-head name drop
order=[(j//H,j%H) for j in drop.flatten().argsort().tolist()]
for k in [1,2,3,4,6,8,12,16]:
    abl=collections.defaultdict(list)
    for l,h in order[:k]: abl[l].append(h)
    d,c,top=eval_abl(dict(abl)); print('D top-%d heads together: name %.3f  control %.3f  name top-1 rate %.3f'%(k,d,c,top))
# random head sets of size 4 for comparison
for r in range(3):
    pick=random.sample(range(L*H),4); abl=collections.defaultdict(list)
    for j in pick: abl[j//H].append(j%H)
    d,c,top=eval_abl(dict(abl)); print('D random 4 heads %s: name %.3f control %.3f'%(['L%dH%d'%(j//H,j%H) for j in pick],d,c))
