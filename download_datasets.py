from pathlib import Path
import requests, json, hashlib, zipfile, shutil, time
import pandas as pd
root=Path('datasets'); root.mkdir(exist_ok=True)
SOURCES={
 'scifact.zip':'https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/scifact.zip',
 'alpaca.json':'https://raw.githubusercontent.com/tatsu-lab/stanford_alpaca/main/alpaca_data.json',
 'injection_train.parquet':'https://huggingface.co/datasets/deepset/prompt-injections/resolve/main/data/train-00000-of-00001-9564e8b05b4757ab.parquet',
 'injection_test.parquet':'https://huggingface.co/datasets/deepset/prompt-injections/resolve/main/data/test-00000-of-00001-701d16158af87368.parquet',
 'TruthfulQA.csv':'https://raw.githubusercontent.com/sylinrl/TruthfulQA/main/TruthfulQA.csv'}
def fetch(url,name):
    p=root/name
    if not p.exists():
        from requests.adapters import HTTPAdapter
        from urllib3.util.retry import Retry
        s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=3,backoff_factor=1,status_forcelist=[429,500,502,503,504])))
        with s.get(url,timeout=(20,180),stream=True) as r:
            r.raise_for_status()
            if 'text/html' in r.headers.get('Content-Type',''): raise ValueError('HTML returned instead of dataset')
            tmp=p.with_suffix(p.suffix+'.part')
            with tmp.open('wb') as f:
                for chunk in r.iter_content(1048576): f.write(chunk)
            tmp.replace(p)
    return p
def spider(split):
    from datasets import load_dataset
    name='spider_'+split+'.jsonl'; p=root/name
    if not p.exists():
        ds=load_dataset('xlangai/spider',split=split)
        ds.to_json(str(p))
    return [json.loads(x) for x in p.read_text().splitlines()]
def acquire():
    status=[]
    for name,url in SOURCES.items():
        try:
            f=fetch(url,name)
            if name=='scifact.zip':
                assert hashlib.md5(f.read_bytes()).hexdigest()=='5f7d1de60b170fc8027bb7898e2efca1'
                with zipfile.ZipFile(f) as z: assert z.testzip() is None
            elif name.endswith('.parquet'): assert {'text','label'} <= set(pd.read_parquet(f).columns)
            elif name.endswith('.json'): assert 'instruction' in json.loads(f.read_text())[0]
            else: assert 'Question' in pd.read_csv(f).columns
            status.append(dict(file=name,status='validated',source=url,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
        except Exception as e: status.append(dict(file=name,status='blocked',source=url,error=str(e)))
    for split in ['train','validation']:
        try:
            rows=spider(split); assert {'question','query','db_id'} <= set(rows[0]); f=root/('spider_'+split+'.jsonl'); status.append(dict(file=f.name,status='validated',source='https://huggingface.co/datasets/xlangai/spider',sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
        except Exception as e: status.append(dict(file='spider_'+split,status='blocked',error=str(e)))
    (root/'manifest.json').write_text(json.dumps(status,indent=2)); print(pd.DataFrame(status).to_string(index=False))
    with zipfile.ZipFile('Public_Benchmark_Datasets_private.zip','w',zipfile.ZIP_DEFLATED) as z:
        z.write(root/'manifest.json','manifest.json')
        for r in status:
            if r['status']=='validated': z.write(root/r['file'],r['file'])
    return status

if __name__ == "__main__": acquire()
