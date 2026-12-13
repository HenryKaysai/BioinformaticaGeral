"""Gera PDBs do NAD com as duas metades marcadas no B-factor (adenosina=10, nicotinamida=90).
Uso: python3 scripts/09_meias_nad.py   (a partir de tarefa-4/)"""
def primeira_mol(path):
    L = open(path).read().split("\n$$$$")[0].split("\n")
    na, nb = int(L[3][0:3]), int(L[3][3:6])
    atoms = [(l.split()[3], *map(float, l.split()[:3])) for l in L[4:4+na]]
    bonds = [(int(l[0:3])-1, int(l[3:6])-1) for l in L[4+na:4+na+nb]]
    return atoms, bonds

def metades(atoms, bonds):
    adj = {i: set() for i in range(len(atoms))}
    for a, b in bonds: adj[a].add(b); adj[b].add(a)
    ponte = [i for i, a in enumerate(atoms) if a[0] == "O"
             and sum(atoms[j][0] == "P" for j in adj[i]) == 2]
    assert len(ponte) == 1, ponte
    p = ponte[0]; adj2 = {i: adj[i] - {p} for i in adj}
    vis, comps = set(), []
    for s in adj:
        if s in vis or s == p: continue
        st, c = [s], set()
        while st:
            x = st.pop()
            if x in c: continue
            c.add(x); st += list(adj2[x] - c)
        vis |= c; comps.append(c)
    assert len(comps) == 2
    nN = lambda c: sum(atoms[i][0] == "N" for i in c)
    ade = max(comps, key=nN)
    return {i: (10 if i in ade else 90) for i in range(len(atoms))}

def escreve(atoms, bonds, half, out):
    keep = [i for i, a in enumerate(atoms) if a[0] != "H"]
    nova = {i: k+1 for k, i in enumerate(keep)}
    cont = {}
    with open(out, "w") as f:
        for i in keep:
            el, x, y, z = atoms[i]; cont[el] = cont.get(el, 0) + 1
            nome = f"{el}{cont[el]}"
            f.write(f"HETATM{nova[i]:5d} {nome:<4s} NAD A   1    {x:8.3f}{y:8.3f}{z:8.3f}  1.00{half[i]:6.2f}          {el:>2s}\n")
        for a, b in bonds:
            if a in nova and b in nova: f.write(f"CONECT{nova[a]:5d}{nova[b]:5d}\n")
        f.write("END\n")
    print(out, sum(half[i] == 10 for i in keep), "átomos adenosina,", sum(half[i] == 90 for i in keep), "nicotinamida")

for src, out in [("prep/1mi3_ligand.sdf", "prep/F6_cristal_metades.pdb"),
                 ("docking/out/vinardo_flex_seed1.sdf", "prep/F6_pose1_metades.pdb")]:
    a, b = primeira_mol(src); escreve(a, b, metades(a, b), out)
