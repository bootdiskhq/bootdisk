"""Join verified Catalog occurrences and Publish assets without changing decisions."""
import hashlib
import json
from pathlib import Path
import shutil


def attach(data, catalog_projection, published, coverage, output, project_asset):
    read=lambda p:json.loads(Path(p).read_text())
    report=read(coverage);assets=read(published)['assets'];catalog={r['entry']:r for r in read(catalog_projection)}
    expected={r['entry'] for r in report['entries'] if r['status']=='selected'}
    if len(assets)!=len(expected) or {a['entry_source_id'] for a in assets}!=expected:
        raise ValueError('Screenshot extraction/publication coverage mismatch')
    source=Path(data);output=Path(output)
    if output.exists() or output.is_symlink():raise ValueError('New data output required')
    index=read(source/'index.json');rows={r['entry']:r for r in index['entries']};changed={}
    for a in assets:
        sid=a['entry_source_id'];doc=read(source/(sid.lower()+'.json'))
        if a['kind']!='screenshot' or a.get('source_ref')!={'entry':sid,'manifest':report['manifest']}:
            raise ValueError('Image source reference mismatch')
        if (doc.get('source_context',{}).get('key',{}).get('manifest')!=report['manifest'] or sid not in catalog
                or catalog[sid].get('source_context',{}).get('key')!={'entry':sid,'manifest':report['manifest']}):
            raise ValueError('Catalog/frontend source mismatch')
        occurrence={'artifact_id':'artifact:sha256:'+a['original']['sha256'],'path':a['source_path']}
        if not any(o['artifact_id']==occurrence['artifact_id'] and o['path']==occurrence['path'] for o in catalog[sid]['occurrences']):
            raise ValueError('Image is not verified by Catalog')
        if any(x['kind']=='screenshot' for x in doc['assets']):raise ValueError('Refusing to replace existing screenshot')
        asset=project_asset(a);doc['assets'].append(asset)
        if occurrence not in doc['occurrences']:doc['occurrences'].append(occurrence)
        if not rows[sid].get('icon'):rows[sid]['icon']=asset
        changed[sid.lower()+'.json']=doc
    shutil.copytree(source,output)
    for name,doc in {**changed,'index.json':index}.items():
        (output/name).write_text(json.dumps(doc,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
    return len(changed)
