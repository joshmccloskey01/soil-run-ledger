# Head ablation, batched. Same 300 stories and cases as mech.py.
import torch, json, re, random, collections, time
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False); random.seed(0); torch.set_num_threads(4)
tok=AutoTokenizer.from_pretrained('/tmp/ts/model')
m=AutoModelForCausalLM.from_pretrained('/tmp/ts/model',attn_implementation='eager').eval()
L,H,D=8,16,16
stories=[s.strip() for s in open('/tmp/ts/val_eval.txt').read().split('<|endoftext|>') if s.strip()]
NAMED=tok.encode(' named')[0]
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
S=S[:300]
S.sort(key=lambda x:len(x['ids']))
B=32; batches=[]
for i in range(0,len(S),B):
    grp=S[i:i+B]; T=max(len(x['ids']) for x in grp)
    ids=torch.full((len(grp),T),50256); 
    for k,x in enumerate(grp): ids[k,:len(x['ids'])]=torch.tensor(x['ids'])
    nb=[];nt=[];nn=[];cb=[];ct=[];cn=[]
    for k,x in enumerate(grp):
        tset=set(x['ts'])
        for t in x['ts']: nb.append(k);nt.append(t);nn.append(x['nid'])
        for t in range(x['intro']+1,len(x['ids'])-1):
            if t%5==0 and t not in tset and x['ids'][t+1]!=x['nid']: cb.append(k);ct.append(t);cn.append(x['ids'][t+1])
    batches.append((ids,*(torch.tensor(v) for v in (nb,nt,nn,cb,ct,cn))))
ABL={}; Z={}
def mk(l):
    def pre(mod,args):
        z=args[0]; Z[l]=z
        if l in ABL:
            z=z.clone()
            for h in ABL[l]: z[...,h*D:(h+1)*D]=MEAN[l][h*D:(h+1)*D]
            return (z,)
    return pre
for l in range(L): m.transformer.h[l].attn.attention.out_proj.register_forward_pre_hook(mk(l))
# mean z over real (unpadded) positions
acc=[torch.zeros(256) for _ in range(L)]; n=0
for b,(ids,*_) in enumerate(batches):
    lens=[len(x['ids']) for x in S[b*B:(b+1)*B]]
    m.transformer(ids)
    for k,ln in enumerate(lens):
        for l in range(L): acc[l]+=Z[l][k,:ln].sum(0)
        n+=ln
MEAN=[a/n for a in acc]
def ev(abl):
    ABL.clear(); ABL.update(abl); a=[];c=[];top=0;N=0
    for ids,nb,nt,nn,cb,ct,cn in batches:
        h=m.transformer(ids).last_hidden_state
        la=torch.log_softmax(m.lm_head(h[nb,nt]),-1); lc=torch.log_softmax(m.lm_head(h[cb,ct]),-1)
        a.append(la[torch.arange(len(nn)),nn]); c.append(lc[torch.arange(len(cn)),cn]); top+=(la.argmax(-1)==nn).sum().item()
    ABL.clear(); a=torch.cat(a); c=torch.cat(c)
    return a.mean().item(), c.mean().item(), top/len(a), len(a), len(c)
t0=time.time()
bn,bc,btop,na,nc=ev({}); print('baseline (batched): name %.3f control %.3f top1 %.3f n=%d control n=%d  [%.1fs]'%(bn,bc,btop,na,nc,time.time()-t0),flush=True)
drop=torch.zeros(L,H); cdrop=torch.zeros(L,H)
for l in range(L):
    for h in range(H):
        a,c,_,_,_=ev({l:[h]}); drop[l,h]=a-bn; cdrop[l,h]=c-bc
    print('layer',l,'done',flush=True)
torch.save(dict(drop=drop,cdrop=cdrop),'/tmp/ts/abl.pt')
v,i=drop.flatten().topk(10,largest=False)
print('single-head ablation, biggest falls in log p(name) [change name | change control]:')
for vv,j in zip(v.tolist(),i.tolist()): print('   L%dH%d  %.3f | %.4f'%(j//H,j%H,vv,cdrop.flatten()[j].item()))
v,i=drop.flatten().topk(3)
print('heads whose removal RAISES log p(name):',', '.join('L%dH%d %.3f'%(j//H,j%H,vv) for vv,j in zip(v.tolist(),i.tolist())))
print('median head: name %.4f control %.4f'%(drop.median().item(),cdrop.median().item()))
v,i=cdrop.flatten().topk(5,largest=False)
print('biggest control falls:',', '.join('L%dH%d %.3f (name %.3f)'%(j//H,j%H,vv,drop.flatten()[j].item()) for vv,j in zip(v.tolist(),i.tolist())))
order=[(j//H,j%H) for j in drop.flatten().argsort().tolist()]
for k in [1,2,3,4,6,8,12,16]:
    abl=collections.defaultdict(list)
    for l,h in order[:k]: abl[l].append(h)
    a,c,top,_,_=ev(dict(abl)); print('top-%d heads together %s: name %.3f control %.3f name top1 %.3f'%(k,['L%dH%d'%x for x in order[:k]] if k<=4 else '',a-bn,c-bc,top),flush=True)
for r in range(5):
    pick=random.sample(range(L*H),4); abl=collections.defaultdict(list)
    for j in pick: abl[j//H].append(j%H)
    a,c,top,_,_=ev(dict(abl)); print('random 4 heads %s: name %.3f control %.3f'%(['L%dH%d'%(j//H,j%H) for j in pick],a-bn,c-bc),flush=True)
