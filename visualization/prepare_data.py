"""Prepare and check public coordinate data for the 1AKI visual comparison."""
from pathlib import Path
from hashlib import sha256
import gzip, xml.etree.ElementTree as ET, json, math
import gemmi

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT
xml_path = ASSETS / '1aki.xml.gz'
cif_path = ASSETS / '1aki.cif'
root = ET.fromstring(gzip.decompress(xml_path.read_bytes()))
ns = {'p':'http://pdbml.pdb.org/schema/pdbx-v50.xsd'}
assert root.attrib['datablockName'].upper() == '1AKI'
atoms = root.findall('./p:atom_siteCategory/p:atom_site', ns)
cif = gemmi.cif.read(str(cif_path)).sole_block()
assert cif.name.upper() == '1AKI'
tags=['id','group_PDB','type_symbol','auth_atom_id','label_alt_id','auth_comp_id','auth_asym_id','auth_seq_id','pdbx_PDB_ins_code','Cartn_x','Cartn_y','Cartn_z','occupancy','B_iso_or_equiv','pdbx_PDB_model_num']
table = cif.find('_atom_site.', tags)
assert table and len(table)==len(atoms)
records = {str(row[0]): dict(zip(tags,list(row))) for row in table}
assert len(records) == len(atoms)
def val(node, name, default=''):
    element=node.find('p:'+name,ns)
    return element.text.strip() if element is not None and element.text is not None else default
lines=[]; mismatches=[]
for node in atoms:
    atom_id=node.attrib['id']; other=records[atom_id]
    for key in ['Cartn_x','Cartn_y','Cartn_z']:
        if not math.isclose(float(val(node,key)),float(other[key]),rel_tol=0,abs_tol=0.0000001):
            mismatches.append((atom_id,key))
    for key in ['group_PDB','type_symbol','auth_atom_id','auth_comp_id','auth_asym_id','auth_seq_id','pdbx_PDB_model_num']:
        if val(node,key) != other[key]: mismatches.append((atom_id,key))
    group=val(node,'group_PDB')
    assert group in ('ATOM','HETATM')
    assert val(node,'pdbx_PDB_model_num')=='1'
    name=val(node,'auth_atom_id');alt=val(node,'label_alt_id',' ');res=val(node,'auth_comp_id')
    chain=val(node,'auth_asym_id');seq=int(val(node,'auth_seq_id'))
    ins=val(node,'pdbx_PDB_ins_code',' ')
    assert len(chain)==len(alt)==len(ins)==1 and 0<int(atom_id)<100000
    x,y,z=(float(val(node,k)) for k in ['Cartn_x','Cartn_y','Cartn_z'])
    occ=float(val(node,'occupancy','1'));b=float(val(node,'B_iso_or_equiv','0'));element=val(node,'type_symbol')
    line=f'{group:<6}{int(atom_id):5d} {name:>4}{alt}{res:>3} {chain}{seq:4d}{ins}   {x:8.3f}{y:8.3f}{z:8.3f}{occ:6.2f}{b:6.2f}          {element:>2}'
    assert len(line)==78 and float(line[30:38])==x and float(line[38:46])==y and float(line[46:54])==z
    lines.append(line)
assert not mismatches,mismatches[:10]
pdb='\n'.join(lines)+'\nEND\n'
(ASSETS/'1aki-from-pdbml.pdb').write_text(pdb)
meta={'entry':'1AKI','xml_atom_records':len(atoms),'cif_atom_records':len(table),'mismatch_count':len(mismatches),'checked':'atom id, group, element, atom name, residue name, chain, sequence, model, XYZ','coordinate_comparison_only':True,'xml_sha256':sha256(xml_path.read_bytes()).hexdigest(),'cif_sha256':sha256(cif_path.read_bytes()).hexdigest(),'xml_derived_pdb_sha256':sha256(pdb.encode()).hexdigest(),'cif_url':'https://files.rcsb.org/download/1AKI.cif','xml_url':'https://files.rcsb.org/download/1AKI.xml.gz'}
(ASSETS/'provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta,indent=2))
