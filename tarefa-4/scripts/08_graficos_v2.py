import pandas as pd, matplotlib.pyplot as plt
d = pd.read_csv("results/poses.csv"); r = pd.read_csv("results/por_corrida.csv")
CUT = 2.0
d["cond"] = d.scoring + "/" + d["mode"]; r["cond"] = r.scoring + "/" + r["mode"]
ordem = ["vina/rigid", "vinardo/rigid", "vina/flex", "vinardo/flex", "vina/flexres"]
npose = d.groupby(["cond", "seed"]).size().groupby("cond").mean()

# A) acerto top-N + sucesso <2 A, com n de poses anotado
res = pd.DataFrame({
    "top1":  r.groupby("cond")["rank_melhor_rmsd"].apply(lambda x: (x <= 1).sum()),
    "top5":  r.groupby("cond")["rank_melhor_rmsd"].apply(lambda x: (x <= 5).sum()),
    "top10": r.groupby("cond")["rank_melhor_rmsd"].apply(lambda x: (x <= 10).sum()),
    "RMSD top-1 < 2 Å": r.groupby("cond").sucesso_top1.sum(),
}).reindex(ordem)
ax = res.plot(kind="bar", figsize=(9, 4.6), rot=12, edgecolor="black")
for i, c in enumerate(ordem):
    ax.annotate(f"{npose[c]:.0f} pose(s)/corrida", (i, 5.15), ha="center", fontsize=8, style="italic")
ax.set_ylim(0, 5.8); ax.set_ylabel("corridas (de 5)"); ax.set_xlabel("")
ax.set_title("Acerto por ranking e sucesso de redocking")
ax.legend(frameon=False, ncol=4, loc="lower center", bbox_to_anchor=(.5, -.42))
plt.tight_layout(); plt.savefig("figures/F8a_acerto.png", dpi=200, bbox_inches="tight"); plt.close()

# B) funil, um painel por funcao de escore, eixo y independente (escalas nao comparaveis)
fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
for ax, sf in zip(axs, ["vina", "vinardo"]):
    for m, g in d[(d.scoring == sf) & (d["mode"] != "rigid")].groupby("mode"):
        ax.scatter(g.rmsd, g.energy, s=18, alpha=.7, label=m)
    ax.axvline(CUT, ls="--", lw=1, c="grey"); ax.set_title(sf + " (rígido omitido: 1 pose, escala não comparável)", fontsize=9)
    ax.set_xlabel("RMSD vs. cristal (Å)"); ax.legend(frameon=False, title="ligante")
axs[0].set_ylabel("energia (kcal/mol)")
plt.tight_layout(); plt.savefig("figures/F8b_funil.png", dpi=200); plt.close()

# C) gap de discriminacao: melhor pose errada - melhor pose nativa
gaps = {}
for c, g in d.groupby("cond"):
    nat, err = g[g.rmsd < CUT], g[g.rmsd >= CUT]
    if len(nat) and len(err): gaps[c] = err.energy.min() - nat.energy.min()
s = pd.Series(gaps).reindex([c for c in ordem if c in gaps])
ax = s.plot(kind="bar", figsize=(6, 4), rot=12, color="steelblue", edgecolor="black")
ax.set_ylabel("gap de discriminação (kcal/mol)"); ax.set_xlabel("")
ax.set_title("Vantagem energética da pose correta")
for i, v in enumerate(s): ax.annotate(f"{v:.2f}", (i, v), ha="center", va="bottom")
plt.tight_layout(); plt.savefig("figures/F8c_gap.png", dpi=200)
print(s.round(3).to_string())
