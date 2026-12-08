# Follow-ups on L7H7 and L5H7. 100 of the same stories.
import torch, json, re
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False); torch.set_num_threads(4)
tok=AutoTokenizer.from_pretrained('/tmp/ts/model')
m=AutoModelForCausalLM.from_pretrained('/tmp/ts/model',attn_implementation='eager').eval()
D=16
stories=[s.strip() for s in open('/tmp/ts/val_eval.txt').read().split('<|endoftext|>') if s.strip()]
NAMED=tok.encode(' named')[0]; NAMES=json.load(open('/tmp/ts/names.json'))['names']
S=[]
for s in stories:
    ids=tok.encode(s)[:512]
    for j in range(len(ids)-1):
        if ids[j]==NAMED:
            nid=ids[j+1]
            if re.fullmatch(r' [A-Z][a-z]+',tok.decode([nid])):
                ts=[t for t in range(j+2,len(ids)-1) if ids[t+1]==nid]
                if ts: S.append(dict(ids=ids,nid=nid,intro=j+1,ts=ts))
            break
S=S[:100]
# 1. OV copying: feed each name's embedding through L7's ln_1 and head 7 value/output, read logits
blk=m.transformer.h[7]; at=blk.attn.attention
WU=m.lm_head.weight; E=m.transformer.wte.weight
Wv=at.v_proj.weight[7*D:8*D]          # 16 x 256
Wo=at.out_proj.weight[:,7*D:8*D]       # 256 x 16
def ovtest(l,h):
    a=m.transformer.h[l].attn.attention
    Wv=a.v_proj.weight[h*D:(h+1)*D]; Wo=a.out_proj.weight[:,h*D:(h+1)*D]
    x=m.transformer.h[l].ln_1(E[NAMES]); out=m.transformer.ln_f(x@Wv.T@Wo.T)
    lg=out@WU.T  # names x vocab
    top1=(lg.argmax(-1)==torch.tensor(NAMES)).float().mean().item()
    sub=lg[:,NAMES]; diag=(sub.argmax(-1)==torch.arange(len(NAMES))).float().mean().item()
    return top1,diag
for lh in [(7,7),(5,7),(7,3),(6,2)]:
    t1,d=ovtest(*lh); print('1. OV copy L%dH%d: name embedding -> own name is top token in whole vocab %.2f; top among the %d names %.2f'%(lh[0],lh[1],t1,len(NAMES),d))
# 2. when does L7H7 look at the name: name-next positions vs other positions after the intro
Z={}; ABL={}; MEAN5=None
def pre5(mod,args):
    if ABL.get('on'):
        z=args[0].clone(); z[...,7*D:8*D]=MEAN5; return (z,)
m.transformer.h[5].attn.attention.out_proj.register_forward_pre_hook(pre5)
# mean of L5 head 7 output for ablation
cap={}
def cap5(mod,args): cap['z']=args[0]
hk=m.transformer.h[5].attn.attention.out_proj.register_forward_pre_hook(cap5)
acc=torch.zeros(D); n=0
for x in S:
    m(torch.tensor([x['ids']])); acc+=cap['z'][0,:,7*D:8*D].sum(0); n+=len(x['ids'])
hk.remove(); MEAN5=acc/n
def measure(abl):
    ABL['on']=abl; on=[];off=[];pron=[]; lpn=[]
    for x in S:
        ids=x['ids']; o=m(torch.tensor([ids]),output_attentions=True)
        A=o.attentions[7][0,7]; lp=torch.log_softmax(o.logits[0],-1)
        namepos=[p for p in range(len(ids)) if ids[p]==x['nid']]; tset=set(x['ts'])
        for t in range(x['intro']+1,len(ids)-1):
            prior=[p for p in namepos if p<=t]; s=A[t,prior].sum().item()
            if t in tset: on.append(s); lpn.append(lp[t,x['nid']].item())
            elif ids[t+1]!=x['nid']: off.append(s)
    ABL['on']=False
    return sum(on)/len(on),sum(off)/len(off),sum(lpn)/len(lpn),len(on),len(off)
a,b,l,n1,n2=measure(False)
print('2. L7H7 attention on earlier copies of the name: when the name is next %.3f (n=%d); at all other positions %.3f (n=%d); log p(name) %.3f'%(a,n1,b,n2,l))
a,b,l,_,_=measure(True)
print('3. same with L5H7 mean-ablated: name next %.3f; other positions %.3f; log p(name) %.3f'%(a,b,l))
# 4. what does L7H7 look at when name is next and it is NOT the name: top attended tokens
from collections import Counter
c=Counter(); tot=0
for x in S:
    ids=x['ids']; o=m(torch.tensor([ids]),output_attentions=True); A=o.attentions[7][0,7]
    for t in x['ts']:
        p=A[t].argmax().item(); c['NAME' if ids[p]==x['nid'] else tok.decode([ids[p]])]+=1; tot+=1
print('4. L7H7 single most-attended token when the name is next:',', '.join('%r %d'%(k,v) for k,v in c.most_common(8)),'of',tot)
