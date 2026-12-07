"""Run with Python 3.10+: python scripts/validate_core.py. No third-party packages."""
import json,pathlib,hashlib
root=pathlib.Path(__file__).resolve().parents[1]
read=lambda n:json.loads((root/'core'/n).read_text(encoding='utf-8'))
entities=read('entities.json');units=read('knowledge_units.json');relations=read('relations.json');sources=read('sources.json');stats=read('statistics.json');schema=read('relation_schema.json')
E={e['id']:e for e in entities};U={u['id']:u for u in units};S={s['id'] for s in sources}
assert len(E)==len(entities) and len(U)==len(units)
assert len({r['id'] for r in relations})==len(relations)
for u in units:
 assert u['subject'] in E and u['object'] in E and u['statement']
 for evidence in u['evidence']:assert evidence['source_id'] in S and evidence['locator']
for r in relations:
 assert r['subject'] in E and r['object'] in E and r['claim_id'] in U
 u=U[r['claim_id']]
 assert (r['subject'],r['predicate'],r['object'])==(u['subject'],u['predicate'],u['object'])
 assert E[r['subject']]['type'] in schema[r['predicate']]['domain']
 assert E[r['object']]['type'] in schema[r['predicate']]['range']
 assert r['evidence']['source_id'] in S
assert (len(units),len(entities),len(relations),len(sources))==(stats['knowledge_units'],stats['entities'],stats['relations'],stats['source_documents'])
print(f'PASS: {len(units)} units, {len(entities)} entities, {len(relations)} relations, {len(sources)} sources.')
print('Structural validity only. Human source review remains pending.')
