# Name recall in TinyStories-8M. Step 1: find the cases, measure the behaviour, test that it reads from context.
import torch, json, re, sys, random
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_grad_enabled(False)
tok=AutoTokenizer.from_pretrained('/tmp/ts/model')
m=AutoModelForCausalLM.from_pretrained('/tmp/ts/model',attn_implementation='eager').eval()
stories=[s.strip() for s in open('/tmp/ts/val_eval.txt').read().split('<|endoftext|>') if s.strip()]
NAMED=tok.encode(' named')[0]
cases=[]   # (story_idx, ids, pos t whose NEXT token is the name, name id)
names=set()
for i,s in enumerate(stories):
    ids=tok.encode(s)[:512]
    for j in range(len(ids)-1):
        if ids[j]==NAMED:
            nid=ids[j+1]; w=tok.decode([nid])
            if re.fullmatch(r' [A-Z][a-z]+',w):
                names.add(nid)
                for t in range(j+2,len(ids)-1):
                    if ids[t+1]==nid: cases.append((i,ids,t,nid,j+1))
            break
print('stories',len(stories),'stories with "named X" single-token',len(set(c[0] for c in cases)),'name cases',len(cases),'distinct names',len(names))
json.dump({'names':sorted(names)},open('/tmp/ts/names.json','w'))
