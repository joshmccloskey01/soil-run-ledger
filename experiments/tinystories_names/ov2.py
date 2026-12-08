# L7H7 OV on the actual layer-7 input at the name position (not the raw embedding).
import torch, json, re
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False)
tok=AutoTokenizer.from_pretrained('/tmp/ts/model')
m=AutoModelForCausalLM.from_pretrained('/tmp/ts/model',attn_implementation='eager').eval()
D=16
stories=[s.strip() for s in open('/tmp/ts/val_eval.txt').read().split('<|endoftext|>') if s.strip()]
NAMED=tok.encode(' named')[0]; NAMES=json.load(open('/tmp/ts/names.json'))['names']
WU=m.lm_head.weight; WUc=WU-WU.mean(0)
for (l,h) in [(7,7),(7,3),(5,7)]:
    a=m.transformer.h[l].attn.attention
    Wv=a.v_proj.weight[h*D:(h+1)*D]; Wo=a.out_proj.weight[:,h*D:(h+1)*D]
    n=0; top=0; topn=0; ranks=[]
    for s in stories[:400]:
        ids=tok.encode(s)[:512]
        if NAMED not in ids[:-1]: continue
        j=ids.index(NAMED); nid=ids[j+1]
        if not re.fullmatch(r' [A-Z][a-z]+',tok.decode([nid])): continue
        o=m(torch.tensor([ids]),output_hidden_states=True)
        x=m.transformer.h[l].ln_1(o.hidden_states[l][0,j+1])
        lg=(x@Wv.T@Wo.T)@WUc.T
        r=(lg>lg[nid]).sum().item(); ranks.append(r); top+=r==0
        topn+=int(NAMES[lg[NAMES].argmax().item()]==nid); n+=1
    ranks.sort()
    print('L%dH%d value of the intro name position -> name logit: top-1 in vocab %d/%d, top among names %d/%d, median rank %d of 50257'%(l,h,top,n,topn,n,ranks[len(ranks)//2]))
