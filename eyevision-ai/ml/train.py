"""Baseline research classifier. Not suitable for clinical use without validation."""
import argparse, json
from pathlib import Path
from collections import Counter
import numpy as np
import torch
from torch import nn
from torch.utils.data import Dataset, DataLoader
from torchvision import models, transforms
from datasets import load_dataset
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

DATASET_ID = 'mujammil131/eyeDiseasDdetectionModel'

class EyeDataset(Dataset):
    def __init__(self, rows, transform): self.rows, self.transform = rows, transform
    def __len__(self): return len(self.rows)
    def __getitem__(self, i):
        row = self.rows[i]
        image = row['image'].convert('RGB')
        return self.transform(image), int(row['label'])

def main():
    p=argparse.ArgumentParser(); p.add_argument('--output-dir', default='ml/artifacts/model'); p.add_argument('--epochs', type=int, default=5); p.add_argument('--batch-size', type=int, default=32); p.add_argument('--i-have-reviewed-dataset-rights', action='store_true'); args=p.parse_args()
    if not args.i_have_reviewed_dataset_rights:
        raise SystemExit('Blocked: review source license, provenance, consent, labels and commercial rights, then pass --i-have-reviewed-dataset-rights.')
    ds=load_dataset(DATASET_ID, split='train')
    if 'image' not in ds.column_names or 'label' not in ds.column_names: raise SystemExit(f'Expected image/label columns; found {ds.column_names}')
    labels=ds.unique('label'); label_to_idx={str(v):i for i,v in enumerate(sorted(labels, key=lambda x:str(x)))}
    ds=ds.map(lambda r: {'label_idx': label_to_idx[str(r['label'])]})
    # If source includes a verified subject ID, replace this image split with GroupShuffleSplit.
    idx=np.arange(len(ds)); y=np.array(ds['label_idx'])
    train_idx,val_idx=train_test_split(idx,test_size=.2,random_state=42,stratify=y)
    train_rows=[{'image':ds[int(i)]['image'],'label':int(ds[int(i)]['label_idx'])} for i in train_idx]
    val_rows=[{'image':ds[int(i)]['image'],'label':int(ds[int(i)]['label_idx'])} for i in val_idx]
    tf_train=transforms.Compose([transforms.Resize((224,224)),transforms.RandomHorizontalFlip(),transforms.ToTensor(),transforms.Normalize([.485,.456,.406],[.229,.224,.225])])
    tf_eval=transforms.Compose([transforms.Resize((224,224)),transforms.ToTensor(),transforms.Normalize([.485,.456,.406],[.229,.224,.225])])
    train_dl=DataLoader(EyeDataset(train_rows,tf_train),batch_size=args.batch_size,shuffle=True,num_workers=0)
    val_dl=DataLoader(EyeDataset(val_rows,tf_eval),batch_size=args.batch_size,shuffle=False,num_workers=0)
    device='cuda' if torch.cuda.is_available() else 'cpu'
    model=models.resnet18(weights=models.ResNet18_Weights.DEFAULT); model.fc=nn.Linear(model.fc.in_features,len(label_to_idx)); model.to(device)
    optimizer=torch.optim.AdamW(model.parameters(),lr=1e-4); loss_fn=nn.CrossEntropyLoss()
    for epoch in range(args.epochs):
        model.train(); running=0
        for x,yb in train_dl:
            x,yb=x.to(device),yb.to(device); optimizer.zero_grad(); loss=loss_fn(model(x),yb); loss.backward(); optimizer.step(); running+=loss.item()
        print(f'epoch {epoch+1}/{args.epochs} train_loss={running/max(1,len(train_dl)):.4f}')
    model.eval(); ys=[]; preds=[]; probs=[]
    with torch.no_grad():
        for x,yb in val_dl:
            logits=model(x.to(device)); prob=logits.softmax(1).cpu().numpy(); probs.extend(prob); preds.extend(prob.argmax(1)); ys.extend(yb.numpy())
    out=Path(args.output_dir); out.mkdir(parents=True,exist_ok=True)
    torch.save(model.cpu().state_dict(),out/'resnet18_state_dict.pt')
    (out/'labels.json').write_text(json.dumps({v:k for k,v in label_to_idx.items()},indent=2))
    metrics={'evaluation_split':'random image-level stratified 80/20; potentially leakage-prone', 'clinical_validity':'not_established', 'classification_report':classification_report(ys,preds,output_dict=True,zero_division=0), 'confusion_matrix':confusion_matrix(ys,preds).tolist(), 'label_mapping':label_to_idx, 'warning':'Do not use these metrics as clinical performance. Use patient/site/device-disjoint external validation.'}
    try: metrics['macro_ovr_auc']=float(roc_auc_score(ys,np.array(probs),multi_class='ovr',average='macro'))
    except Exception: metrics['macro_ovr_auc']=None
    (out/'metrics.json').write_text(json.dumps(metrics,indent=2))
    print(json.dumps(metrics,indent=2))
if __name__=='__main__': main()
