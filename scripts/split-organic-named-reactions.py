"""
Inject separate beginner (noob-box) sections for named reactions / key
sub-mechanisms into each Organic Reaction Mechanisms unit.
Inserted after the unit overview noob-box, before real-world.
"""
from __future__ import annotations

import re
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "subjects" / "04-organic-reaction-mechanisms.html"

MARKER = "<!-- named-reaction-splits -->"


def box(title: str, lead: str, intuition: str, bullets: list[str], remember: str) -> str:
    lis = "\n".join(f"            <li>{b}</li>" for b in bullets)
    return f"""
        <h3 class="named-rxn">{title}</h3>
        <div class="noob-box named-rxn-box">
          <div class="noob-label">For beginners · named topic</div>
          <h4>{title}</h4>
          <p>{lead}</p>
          <p><strong>Mechanism intuition:</strong> {intuition}</p>
          <ul>
{lis}
          </ul>
          <p class="remember"><strong>Remember:</strong> {remember}</p>
        </div>
"""


# Unit number (1-8) -> list of boxes
SPLITS: dict[int, list[str]] = {
    1: [
        box(
            "S<sub>N</sub>2 mechanism",
            "One concerted step: the nucleophile attacks the back side of the carbon while the leaving group departs. Rate depends on both substrate and nucleophile.",
            "Imagine swapping a handshake from the opposite side — the carbon’s configuration inverts (Walden inversion).",
            [
                "Best for methyl / primary (unhindered) carbons.",
                "Strong Nu + polar aprotic solvent (DMF, DMSO, acetone) favours S<sub>N</sub>2.",
                "Leaving group ability: I<sup>&minus;</sup> &gt; Br<sup>&minus;</sup> &gt; Cl<sup>&minus;</sup> &gt; F<sup>&minus;</sup>; tosylate/triflate are excellent.",
            ],
            "S<sub>N</sub>2 = simultaneous, back-side attack, inversion, rate = k[RX][Nu].",
        ),
        box(
            "S<sub>N</sub>1 mechanism",
            "Two steps: the leaving group leaves first to make a planar carbocation; then the nucleophile attacks from either face (often racemisation).",
            "The slow step is ionisation — only [RX] appears in the rate law.",
            [
                "Tertiary &gt; secondary ≫ primary (carbocation stability).",
                "Polar protic solvents stabilise the carbocation and leaving group.",
                "Watch for rearrangements (hydride / alkyl shifts) to a more stable carbocation.",
            ],
            "S<sub>N</sub>1 = leave first, carbocation, racemisation, rate = k[RX].",
        ),
        box(
            "SET mechanism",
            "Single-electron transfer: the nucleophile (or a reductant) donates one electron, forming radical / radical-anion intermediates instead of a classical polar Nu attack.",
            "Think “electron hop first, bond rearrange later” — common with aromatic systems and some metal-mediated substitutions.",
            [
                "Often competes with S<sub>N</sub>2 when Nu is highly reducing.",
                "Radical clocks and stereochemistry help diagnose SET vs polar pathways.",
                "Links to S<sub>RN</sub>1 on aromatic rings (Unit 4).",
            ],
            "SET = one-electron transfer; look for radical evidence, not just inversion/racemisation.",
        ),
        box(
            "Neighbouring group participation (NGP)",
            "An adjacent lone pair, π bond, or σ bond assists departure of the leaving group, forming a cyclic intermediate (anchimeric assistance).",
            "The neighbour “helps from the side,” speeding the reaction and often controlling stereochemistry (retention / double inversion).",
            [
                "Classic donors: &minus;COO<sup>&minus;</sup>, &minus;OR, &minus;NR<sub>2</sub>, halogen, C=C, phenyl.",
                "Phenonium ion and norbornyl (nonclassical) systems are textbook NGP cases.",
                "Signature: rate much faster than expected; unusual stereo outcome.",
            ],
            "NGP = neighbour assists LG leaving → cyclic intermediate → rate up + stereo control.",
        ),
        box(
            "Carbocations, rearrangements &amp; NMR detection",
            "Classical carbocations are trivalent C<sup>+</sup>; nonclassical ions delocalise charge over more atoms (e.g. 2-norbornyl). Rearrangements move H or alkyl to give a more stable cation.",
            "If a more stable carbocation is one shift away, expect rearrangement products.",
            [
                "Stability: 3&deg; &gt; 2&deg; &gt; 1&deg; ≫ methyl; allylic/benzylic are resonance-stabilised.",
                "Phenonium ions form when a phenyl ring participates (NGP).",
                "Low-temperature NMR can detect long-lived carbocations (superacid media).",
            ],
            "Carbocation = planar; rearrangements chase stability; NMR can “see” persistent cations.",
        ),
        box(
            "S<sub>N</sub>i and special carbons (allylic, trigonal, vinylic)",
            "S<sub>N</sub>i is an intramolecular substitution with retention of configuration (common with thionyl chloride on alcohols under some conditions). Allylic carbons can react by S<sub>N</sub>1/S<sub>N</sub>2/S<sub>N</sub>2′; vinylic carbons resist ordinary S<sub>N</sub>2.",
            "Ask: is the carbon saturated? allylic? vinyl? Each has different allowed pathways.",
            [
                "Allylic: resonance-stabilised cations; possible S<sub>N</sub>2′ (Nu attacks γ-carbon).",
                "Aliphatic trigonal (e.g. acyl): addition–elimination at C=O, not classic S<sub>N</sub>2.",
                "Vinylic / aryl: need special routes (elimination–addition, metal catalysis) — not everyday S<sub>N</sub>2.",
            ],
            "S<sub>N</sub>i → retention; allylic is special; vinyl ≠ easy S<sub>N</sub>2.",
        ),
        box(
            "Phase-transfer catalysis, ultrasound &amp; ambident nucleophiles",
            "Phase-transfer catalysts (quaternary ammonium salts) shuttle Nu<sup>&minus;</sup> into organic phase so S<sub>N</sub>2 can run on water-insoluble substrates. Ultrasound can accelerate heterogeneous reactions. Ambident nucleophiles (e.g. CN<sup>&minus;</sup>, enolate O vs C) can attack from two sites — regioselectivity matters.",
            "PTC = “ferry the ion”; ambident = “which atom of Nu attacks?”",
            [
                "CN<sup>&minus;</sup>: C-attack → nitrile; N-attack → isonitrile (conditions control).",
                "Enolates: O-alkylation vs C-alkylation depends on hard/soft electrophile and solvent.",
                "PTC + primary halide + polar conditions → clean industrial S<sub>N</sub>2.",
            ],
            "PTC moves Nu into organic phase; ambident Nu → choose C vs O (or C vs N) attack.",
        ),
    ],
    2: [
        box(
            "S<sub>E</sub>2 mechanism",
            "Concerted electrophilic substitution at an electron-rich carbon (enol, enolate, organometallic): electrophile E<sup>+</sup> arrives as the old C–H or C–M bond breaks.",
            "Roles are reversed from S<sub>N</sub>2 — the carbon is the nucleophile.",
            [
                "Rate depends on both substrate and electrophile.",
                "Common in enolate alkylation and organometallic quench with E<sup>+</sup>.",
                "Solvent polarity affects how “naked” the carbanion-like centre is.",
            ],
            "S<sub>E</sub>2 = concerted; electron-rich C attacked by E<sup>+</sup>.",
        ),
        box(
            "S<sub>E</sub>i (internal) mechanism",
            "The electrophile is delivered intramolecularly from within the same molecule (or a tightly held complex) — no free external E<sup>+</sup> needed in the rate-limiting geometry.",
            "Think of the electrophile “already sitting next to” the carbon that will be substituted.",
            [
                "Often invoked for some organometallic and cyclic transition-state substitutions.",
                "Stereochemistry can be highly controlled by the cyclic arrangement.",
                "Contrast with open S<sub>E</sub>2 where E<sup>+</sup> approaches from solution.",
            ],
            "S<sub>E</sub>i = internal delivery of electrophile; cyclic TS.",
        ),
        box(
            "S<sub>E</sub>1 mechanism &amp; double-bond shifts",
            "Stepwise: a leaving group (or proton) departs first to give a carbanion (or highly polarised intermediate); then E<sup>+</sup> traps it. Electrophilic substitution can be accompanied by double-bond migration to the more stable tautomer/alkene.",
            "If the intermediate can rearrange its π system, the product double bond may not stay where you started.",
            [
                "Favoured when the carbanion is stabilised (enolates, resonance).",
                "Solvent polarity and leaving-group ability shift S<sub>E</sub>1 vs S<sub>E</sub>2.",
                "Watch keto–enol tautomerism after substitution on enols.",
            ],
            "S<sub>E</sub>1 = leave first, then E<sup>+</sup>; double bonds may shift.",
        ),
    ],
    3: [
        box(
            "Arenium ion (S<sub>E</sub>Ar) mechanism",
            "Electrophile attacks the aromatic ring, temporarily destroying aromaticity to form a σ-complex (arenium / Wheland intermediate); then a base removes H<sup>+</sup> and aromaticity returns.",
            "Step 1 (slow) = make the arenium ion; Step 2 (fast) = restore the aromatic sextet.",
            [
                "Energy profile: high hill for σ-complex, then quick drop after deprotonation.",
                "Activating groups speed Step 1; deactivating groups slow it.",
                "Always draw the resonance forms of the arenium ion for directing effects.",
            ],
            "EAS = arenium ion intermediate; aromaticity lost then regained.",
        ),
        box(
            "Orientation: ortho / para vs meta &amp; ipso attack",
            "Substituents already on the ring decide where the next E<sup>+</sup> goes. Ortho/para directors donate electrons; meta directors withdraw. Ipso attack means E<sup>+</sup> hits the carbon that already holds a substituent (can lead to substitution of that group).",
            "Draw resonance of the arenium ion — the most stable cation path wins.",
            [
                "o/p directors: &minus;OH, &minus;NH<sub>2</sub>, &minus;OR, alkyl, halogen (halogen deactivates but still o/p).",
                "Meta directors: &minus;NO<sub>2</sub>, &minus;CN, &minus;CHO, &minus;COOH, &minus;SO<sub>3</sub>H.",
                "Ortho/para ratio depends on steric bulk of E<sup>+</sup> and existing groups.",
            ],
            "Directing = resonance control of arenium ion; ipso = attack at substituted carbon.",
        ),
        box(
            "Diazonium coupling",
            "Arene diazonium ions (ArN<sub>2</sub><sup>+</sup>) act as electrophiles toward activated aromatics (phenols, anilines), giving azo dyes (Ar–N=N–Ar′).",
            "The diazonium nitrogen is the electrophilic site; the activated ring attacks it (EAS-like).",
            [
                "Requires strongly activated coupling partner (phenol/aniline).",
                "pH control: phenoxide (basic) vs aniline (mildly acidic) conditions differ.",
                "Huge in dye and indicator chemistry (methyl orange, etc.).",
            ],
            "Diazonium + activated Ar–H → azo dye; classic electrophilic aromatic path.",
        ),
        box(
            "Vilsmeier reaction",
            "Formylation of activated aromatics using DMF + POCl<sub>3</sub> (Vilsmeier–Haack reagent) to install a –CHO group.",
            "POCl<sub>3</sub> activates DMF into an electrophilic iminium species that does EAS; aqueous work-up gives the aldehyde.",
            [
                "Works best on electron-rich rings (anilines, phenols, electron-rich heterocycles).",
                "Product is Ar–CHO after hydrolysis of the iminium intermediate.",
                "Milder / more selective than Gattermann–Koch for many substrates.",
            ],
            "Vilsmeier = DMF/POCl<sub>3</sub> → formyl group on activated aromatic.",
        ),
        box(
            "Gattermann–Koch reaction",
            "Formylation of benzene/alkylbenzenes using CO + HCl with AlCl<sub>3</sub>/CuCl catalysis to give aromatic aldehydes.",
            "An electrophile equivalent to “HCO<sup>+</sup>” is generated in situ and attacks the ring (EAS).",
            [
                "Classic route to benzaldehyde from benzene under pressure (CO).",
                "Needs Lewis acid; less useful for strongly deactivated rings.",
                "Compare with Vilsmeier for activated substrates.",
            ],
            "Gattermann–Koch = CO/HCl/AlCl<sub>3</sub> formylation of aromatics.",
        ),
    ],
    4: [
        box(
            "S<sub>N</sub>Ar (addition–elimination)",
            "Nucleophile adds to an electron-poor aromatic carbon bearing a leaving group, forming a Meisenheimer complex; then the leaving group departs and aromaticity returns.",
            "Needs EWGs (especially ortho/para nitro) to stabilise the anionic intermediate.",
            [
                "Leaving-group order often F &gt; Cl &gt; Br &gt; I (addition is rate-limiting).",
                "More nitro groups → faster S<sub>N</sub>Ar.",
                "Product looks like substitution, but mechanism is addition then elimination.",
            ],
            "S<sub>N</sub>Ar = Meisenheimer intermediate; needs EWG on the ring.",
        ),
        box(
            "Aromatic S<sub>N</sub>1 &amp; benzyne mechanisms",
            "Rare aromatic S<sub>N</sub>1: aryl cation after LG leaves (needs special stabilisation). Benzyne: strong base eliminates HX from haloarene → reactive triple bond in the ring; Nu adds to either carbon of the triple bond.",
            "No activating nitro? Strong base + heat → think benzyne, not S<sub>N</sub>Ar.",
            [
                "Benzyne often gives mixture of regioisomers (Nu can add either side).",
                "Evidence: trapping with dienes, isotopic labelling, cine-substitution.",
                "Aryl cations are high-energy — true Ar S<sub>N</sub>1 is uncommon.",
            ],
            "Benzyne = elimination–addition; S<sub>N</sub>Ar needs nitro (or similar EWG).",
        ),
        box(
            "S<sub>RN</sub>1 mechanism",
            "Radical-nucleophilic aromatic substitution: initiation by electron transfer, radical chain, Nu attaches to the aryl radical intermediate.",
            "Links SET chemistry with aromatic substitution — light or solvated electrons often start the chain.",
            [
                "Works on some unactivated aryl halides under radical conditions.",
                "Chain: ArX<sup>&minus;</sup>· → Ar· + X<sup>&minus;</sup>; Ar· + Nu<sup>&minus;</sup> → ArNu<sup>&minus;</sup>· …",
                "Inhibited by radical scavengers — useful diagnostic.",
            ],
            "S<sub>RN</sub>1 = radical chain on aromatic; not polar Meisenheimer.",
        ),
        box(
            "Von Richter rearrangement",
            "Reaction of aromatic nitro compounds with cyanide leading to a carboxylic acid with the carboxyl appearing meta to the original nitro (cine-substitution pattern).",
            "Multi-step involving Meisenheimer-like adducts and rearrangement of the side chain.",
            [
                "Classic curiosity of aromatic reactivity with CN<sup>&minus;</sup> / nitro aromatics.",
                "Product orientation is not simple ortho displacement.",
                "Exam focus: recognise name + unusual regiochemistry.",
            ],
            "Von Richter = nitroarene + CN<sup>&minus;</sup> → meta-related carboxylic acid (rearrangement).",
        ),
        box(
            "Sommelet–Hauser rearrangement",
            "Rearrangement of benzylic quaternary ammonium salts under strong base, moving a group onto the ortho position of the aromatic ring via an ylide intermediate.",
            "Base makes a nitrogen ylide; the benzyl-type anion attacks the ring ortho, then aromatises.",
            [
                "Needs benzylic quaternary ammonium substrate.",
                "Competes with Stevens rearrangement (different ylide fate).",
                "Useful for ortho-substituted aromatic amines after work-up sequences.",
            ],
            "Sommelet–Hauser = ylide → ortho rearrangement on ArCH<sub>2</sub>NR<sub>3</sub><sup>+</sup>.",
        ),
        box(
            "Smiles rearrangement",
            "Intramolecular nucleophilic aromatic substitution where a nucleophilic side chain displaces a leaving group on the same aromatic system, often relocating the chain.",
            "The molecule attacks itself (S<sub>N</sub>Ar-like) — geometry of the tether matters.",
            [
                "Common with o-substituted diaryl ethers / sulfonamides under base.",
                "Can rearrange heteroatom connectivity (O, N, S tethers).",
                "Exam: recognise intramolecular S<sub>N</sub>Ar pattern.",
            ],
            "Smiles = intramolecular S<sub>N</sub>Ar rearrangement of a tethered Nu.",
        ),
    ],
    5: [
        box(
            "Radical chain substitution (initiation → propagation → termination)",
            "Free-radical halogenation of alkanes: light/heat/peroxide starts radicals; Br· or Cl· abstracts H; R· captures X<sub>2</sub>; chains end when two radicals combine.",
            "Ask “who has the weakest C–H?” — that is where selective radicals (Br·) prefer to abstract.",
            [
                "Initiation: X<sub>2</sub> → 2 X· (or peroxide → RO·).",
                "Propagation: X· + RH → HX + R·; R· + X<sub>2</sub> → RX + X·.",
                "Termination: R· + R· or R· + X· → closed-shell products.",
            ],
            "Radical halogenation = chain; Br selective, Cl less selective.",
        ),
        box(
            "Bridgehead reactivity &amp; solvent effects",
            "Bridgehead carbons in rigid cages resist planar radical (or carbocation) geometry, so radical halogenation at bridgeheads is difficult. Solvents can cage radicals or transfer H (affecting selectivity).",
            "If the radical cannot flatten, the reaction struggles — Bredt-type ideas for radicals.",
            [
                "Bridgehead RX hard to form / react via radical paths.",
                "Aromatic substrates can undergo radical substitution under forcing conditions.",
                "Neighbouring group assistance can still appear in some radical pathways.",
            ],
            "Bridgehead ≠ easy radical centre; solvent cages change outcomes.",
        ),
        box(
            "Allylic halogenation with NBS",
            "N-Bromosuccinimide keeps [Br<sub>2</sub>] very low so Br· abstracts allylic H instead of adding Br<sub>2</sub> across the C=C bond.",
            "Low bromine concentration = substitution wins over electrophilic addition.",
            [
                "Allylic / benzylic C–H are preferred (resonance-stabilised R·).",
                "Initiators (peroxide, AIBN) or light help start the chain.",
                "Product: allylic bromide for further S<sub>N</sub>2 / elimination chemistry.",
            ],
            "NBS = allylic Br without flooding the alkene with Br<sub>2</sub>.",
        ),
        box(
            "Oxidation of aldehydes &amp; auto-oxidation",
            "Aldehydes can oxidise to carboxylic acids via radical pathways (peracids / aerial oxygen). Auto-oxidation is slow radical oxidation of organics by O<sub>2</sub> (important in spoilage and polymer aging).",
            "O<sub>2</sub> is a ground-state diradical — it starts many unwanted radical oxidations.",
            [
                "Aldehyde → RCO<sub>3</sub>H / RCOOH under O<sub>2</sub> or oxidants.",
                "Inhibitors (BHT) quench radical chains in food and polymers.",
                "Exam: connect auto-oxidation to radical initiation by O<sub>2</sub>.",
            ],
            "Auto-oxidation = radical + O<sub>2</sub>; aldehydes oxidise easily.",
        ),
        box(
            "Alkyne coupling &amp; arylation by diazonium salts",
            "Terminal alkynes can couple under radical / oxidative conditions (related to Glaser-type chemistry in broader radical C–C forming). Arenediazonium salts can arylate aromatics via radical pathways (Gomberg–Bachmann-type).",
            "Diazonium → aryl radical (loss of N<sub>2</sub>) → new Ar–Ar′ bond.",
            [
                "Arylation: ArN<sub>2</sub><sup>+</sup> + Ar′H → Ar–Ar′ (radical).",
                "Competes with Sandmeyer when copper salts divert the radical to Ar–X.",
                "Useful for biaryl motifs when conditions are controlled.",
            ],
            "Diazonium can arylate via radicals; copper can divert to Sandmeyer.",
        ),
        box(
            "Sandmeyer reaction",
            "Aryl diazonium salts treated with CuCl, CuBr, or CuCN give Ar–Cl, Ar–Br, or Ar–CN. Mechanism involves copper-mediated radical pathways with N<sub>2</sub> loss.",
            "Aniline → diazonium → copper salt → functionalised arene.",
            [
                "CuCl → aryl chloride; CuBr → aryl bromide; CuCN → aryl nitrile.",
                "Key industrial / pharma handle for installing halogen or CN on aromatics.",
                "Contrast with ionic S<sub>N</sub>Ar — Sandmeyer works without nitro activation.",
            ],
            "Sandmeyer = ArN<sub>2</sub><sup>+</sup> + CuX → Ar–X (radical / Cu-mediated).",
        ),
        box(
            "Free-radical rearrangement",
            "Like carbocations, some radicals rearrange (1,2-shifts of aryl or other groups) when a more stable radical results.",
            "If a better radical is one bond away, expect rearranged products in radical reactions.",
            [
                "Aryl shifts are more common than alkyl shifts in radicals.",
                "Diagnose with product studies and radical clocks.",
                "Competes with simple abstraction / addition paths.",
            ],
            "Radical rearrangements chase a more stable unpaired-electron centre.",
        ),
        box(
            "Hunsdiecker reaction",
            "Silver (or related) salts of carboxylic acids react with Br<sub>2</sub> to give alkyl bromides with one less carbon (decarboxylative bromination) via radical intermediates.",
            "RCOOAg + Br<sub>2</sub> → R–Br + CO<sub>2</sub> + AgBr — chain shortens by one carbon.",
            [
                "Classic route from RCOOH to R–Br (one carbon shorter).",
                "Radical decarboxylation after formation of RCOO· / R·.",
                "Exam staple named reaction under free-radical chapter.",
            ],
            "Hunsdiecker = RCOOAg + Br<sub>2</sub> → R–Br + CO<sub>2</sub> (radical).",
        ),
    ],
    6: [
        box(
            "Electrophilic addition to C=C",
            "Alkene π electrons attack E<sup>+</sup> (H<sup>+</sup>, Br<sup>+</sup>, …), forming a carbocation or onium ion; then Nu<sup>&minus;</sup> adds. Usually Markovnikov regiochemistry.",
            "E<sup>+</sup> first → carbocation (or bromonium) → Nu second.",
            [
                "Br<sub>2</sub> addition is anti via bromonium ion.",
                "Watch rearrangements of carbocation intermediates.",
                "Acid-catalysed hydration → Markovnikov alcohol.",
            ],
            "Electrophilic addition: Markovnikov; Br<sub>2</sub> = anti.",
        ),
        box(
            "Nucleophilic addition &amp; Michael reaction",
            "Electron-poor alkenes (α,β-unsaturated carbonyls) accept Nu at the β-carbon (1,4-addition) — the Michael reaction.",
            "Nu prefers the soft β-carbon of C=C–C=O under many conditions (vs 1,2-attack at C=O).",
            [
                "Michael donor: enolate, thiolate, amine, etc.",
                "Michael acceptor: enone, enoate, acrylonitrile-type systems.",
                "Key C–C bond forming tool in synthesis and industry.",
            ],
            "Michael = Nu to β-carbon of α,β-unsaturated carbonyl (1,4).",
        ),
        box(
            "Radical addition (incl. peroxide effect)",
            "Radicals add to the less hindered end of C=C. HBr + peroxide gives anti-Markovnikov alkyl bromide.",
            "Br· adds to terminal carbon → more stable radical → then abstract H from HBr.",
            [
                "Peroxide effect is special for HBr (not HCl/HI the same way).",
                "Regiochemistry opposite to ionic HBr addition.",
                "Links Unit 5 radical logic to Unit 6 additions.",
            ],
            "HBr / peroxide → anti-Markovnikov addition.",
        ),
        box(
            "Addition to cyclopropane rings",
            "Strained three-membered rings can open under electrophilic conditions, adding reagents across a C–C bond of the ring (relief of angle strain).",
            "Cyclopropane behaves a bit like a weak π bond toward electrophiles.",
            [
                "Halogens can give 1,3-dihalides after ring opening.",
                "Strain energy drives reactivity.",
                "Stereochemistry depends on the opening path.",
            ],
            "Cyclopropane can “add” electrophiles by ring opening.",
        ),
        box(
            "Hydrogenation of C=C, C≡C and aromatic rings",
            "H<sub>2</sub> with metal catalysts (Pd, Pt, Ni) adds syn across multiple bonds. Aromatic rings need harsher conditions for full hydrogenation.",
            "Both H atoms come from the catalyst surface — syn addition.",
            [
                "Alkenes / alkynes reduce more easily than benzene rings.",
                "Partial hydrogenation of alkynes (Lindlar) → cis-alkene.",
                "Chemoselectivity: which π bond reduces first.",
            ],
            "Catalytic hydrogenation = syn; aromatics need stronger conditions.",
        ),
        box(
            "Hydroboration–oxidation",
            "BH<sub>3</sub> (or R<sub>2</sub>BH) adds syn to alkenes with B on the less substituted carbon; oxidation replaces B with OH → anti-Markovnikov alcohol, syn stereochemistry.",
            "Boron goes to the less crowded carbon; H and OH end up cis.",
            [
                "No carbocation — no rearrangements.",
                "Anti-Markovnikov alcohol from alkene.",
                "Concerted four-centre TS for hydroboration step.",
            ],
            "Hydroboration = syn, anti-Markovnikov alcohol after oxidation.",
        ),
        box(
            "Sharpless asymmetric epoxidation",
            "Allylic alcohols are epoxidised with t-BuOOH and a chiral Ti–tartrate catalyst to give enantiomerically enriched epoxides.",
            "The catalyst chooses which face of the alkene gets the oxygen (asymmetric induction).",
            [
                "Substrate: allylic alcohol is crucial for binding.",
                "High ee possible — Nobel-recognised methodology.",
                "Epoxide = syn addition of O across C=C.",
            ],
            "Sharpless AE = chiral epoxide from allylic alcohol + Ti/tartrate/t-BuOOH.",
        ),
    ],
    7: [
        box(
            "Metal hydride reduction (NaBH<sub>4</sub>, LiAlH<sub>4</sub>)",
            "Hydride (H<sup>&minus;</sup>) attacks C=O (and other polar multiple bonds). NaBH<sub>4</sub> mainly reduces aldehydes/ketones; LiAlH<sub>4</sub> also reduces esters, acids, and nitriles.",
            "Nu = H<sup>&minus;</sup> → tetrahedral intermediate → alcohol (or amine from nitrile).",
            [
                "NaBH<sub>4</sub>: milder, selective for aldehydes/ketones.",
                "LiAlH<sub>4</sub>: stronger; esters → 1&deg; alcohols; nitriles → amines.",
                "Conjugated systems: 1,2 vs 1,4 reduction depends on reagent.",
            ],
            "NaBH<sub>4</sub> = ketones/aldehydes; LiAlH<sub>4</sub> = almost all carbonyls + nitriles.",
        ),
        box(
            "Grignard, organozinc &amp; organolithium addition",
            "Organometallic reagents deliver carbanion-like R<sup>&minus;</sup> to C=O, making new C–C bonds. After aqueous work-up you get alcohols. Esters react with two equivalents of Grignard.",
            "R–M is a carbon nucleophile aimed at the carbonyl carbon.",
            [
                "Aldehyde → 2&deg; alcohol; ketone → 3&deg; alcohol.",
                "Ester + 2 RMgX → 3&deg; alcohol (two identical R groups).",
                "Acids quench Grignard (acid–base) — not useful for C–C formation.",
            ],
            "Grignard = C–C bond at C=O; esters need two equivalents.",
        ),
        box(
            "Wittig reaction",
            "A phosphonium ylide (Ph<sub>3</sub>P=CHR) attacks a carbonyl; after oxaphosphetane collapse you get an alkene and Ph<sub>3</sub>P=O — C=O becomes C=C.",
            "Ylide carbon attacks C=O; oxygen ends up on phosphorus.",
            [
                "Stabilised ylides → mainly E-alkenes; unstabilised → more Z.",
                "Great for installing alkenes with defined position.",
                "By-product Ph<sub>3</sub>P=O is stoichiometric waste (green-chem issue).",
            ],
            "Wittig = carbonyl → alkene via phosphonium ylide.",
        ),
        box(
            "Aldol condensation",
            "An enolate (α-carbon nucleophile) attacks another carbonyl; the β-hydroxy carbonyl product often dehydrates to an α,β-unsaturated carbonyl.",
            "One carbonyl provides the enolate; the other provides the electrophilic C=O.",
            [
                "Needs at least one partner with α-H (unless directed/cross aldol).",
                "Base or acid catalysis; dehydration common under heat/base.",
                "Crossed aldol: use a non-enolisable aldehyde (e.g. PhCHO) + enolisable partner.",
            ],
            "Aldol = enolate + C=O → β-hydroxy (then often enone).",
        ),
        box(
            "Knoevenagel condensation",
            "Active methylene compounds (malonic ester, cyanoacetate) condense with aldehydes (often aromatic) under mild base to give conjugated alkenes.",
            "Very acidic α-H → easy enolate → attack on ArCHO → dehydrate.",
            [
                "Typical base: piperidine, pyridine, weak amine bases.",
                "Product: ArCH=C(EWG)<sub>2</sub> type conjugated systems.",
                "Softer / more selective than harsh Aldol for many aromatics.",
            ],
            "Knoevenagel = active methylene + aldehyde → conjugated alkene.",
        ),
        box(
            "Claisen condensation",
            "Ester enolate attacks another ester; alkoxide leaves to give a β-keto ester. Needs enolisable ester (α-H) and alkoxide base matched to the ester alkyl group.",
            "Ester + ester → β-keto ester (C–C bond at the α-carbon).",
            [
                "Classic: 2 EtOAc + NaOEt → ethyl acetoacetate.",
                "Base should match OR of ester (avoid transesterification mess).",
                "Different from Aldol (Aldol uses aldehyde/ketone electrophile).",
            ],
            "Claisen = ester enolate + ester → β-keto ester.",
        ),
        box(
            "Mannich reaction",
            "An enolisable carbonyl, formaldehyde (or other aldehyde), and an amine combine to give a β-aminocarbonyl (Mannich base) via an iminium electrophile.",
            "Enol/enolate attacks R<sub>2</sub>N=CH<sub>2</sub><sup>+</sup> (not free formaldehyde alone).",
            [
                "Three-component: ketone + HCHO + R<sub>2</sub>NH.",
                "Product: RCOCH<sub>2</sub>CH<sub>2</sub>NR<sub>2</sub> (from acetone-type cases).",
                "Important in alkaloid and drug synthesis logic.",
            ],
            "Mannich = enol + iminium → β-aminocarbonyl.",
        ),
        box(
            "Benzoin condensation",
            "Two aromatic aldehydes couple under cyanide (or modern NHC) catalysis to give a α-hydroxy ketone (benzoin).",
            "CN<sup>&minus;</sup> makes one aldehyde’s carbon nucleophilic (umpolung), then it attacks the other ArCHO.",
            [
                "Classic catalyst: cyanide; polarity reversal of the aldehyde carbon.",
                "Works well for aromatic aldehydes.",
                "Product: ArCH(OH)COAr.",
            ],
            "Benzoin = ArCHO + ArCHO (CN<sup>&minus;</sup>) → α-hydroxy ketone.",
        ),
        box(
            "Perkin reaction",
            "Aromatic aldehydes condense with acid anhydrides (with carboxylate base) to give α,β-unsaturated aromatic acids (cinnamic acid type).",
            "Anhydride enolate-like species attacks ArCHO; after eliminations you get ArCH=CHCOOH.",
            [
                "Classic: PhCHO + (CH<sub>3</sub>CO)<sub>2</sub>O → cinnamic acid.",
                "Needs aromatic aldehyde for best results.",
                "Related conceptually to Aldol / Knoevenagel family.",
            ],
            "Perkin = ArCHO + anhydride → ArCH=CHCOOH.",
        ),
        box(
            "Stobbe condensation",
            "Succinic ester (or related diester) enolates condense with ketones/aldehydes to give alkylidene succinic acid derivatives after work-up.",
            "Diester enolate attacks C=O; lactone / half-ester intermediates often appear before the unsaturated product.",
            [
                "Typical partner: diethyl succinate + ketone.",
                "Useful for branched unsaturated diacid frameworks.",
                "Exam: name recognition + enolate + carbonyl motif.",
            ],
            "Stobbe = succinate ester enolate + ketone/aldehyde → unsaturated acid derivative.",
        ),
        box(
            "Ester / amide hydrolysis &amp; ester ammonolysis",
            "Esters and amides undergo nucleophilic acyl substitution: Nu attacks C=O, then the leaving group (OR or NR<sub>2</sub>) departs. Ammonolysis: NH<sub>3</sub> converts esters to amides.",
            "Addition–elimination at the acyl carbon — not S<sub>N</sub>2 at alkyl carbon.",
            [
                "Base hydrolysis of esters (saponification) is irreversible (carboxylate).",
                "Acid hydrolysis is reversible (equilibrium).",
                "Amides are harder to hydrolyse than esters (poorer leaving group).",
            ],
            "Acyl substitution: Nu adds to C=O, then LG leaves; NH<sub>3</sub> + ester → amide.",
        ),
    ],
    8: [
        box(
            "E2 mechanism",
            "Concerted elimination: base removes β-H while the leaving group departs; H and LG must be anti-periplanar. Rate = k[RX][base].",
            "One step — draw Newman projection to see which alkene forms.",
            [
                "Strong base, good LG, heat favour E2 over S<sub>N</sub>2.",
                "Bulky base (t-BuO<sup>&minus;</sup>) can give Hofmann (less substituted) alkene.",
                "Usually Zaitsev (more substituted) alkene with small bases.",
            ],
            "E2 = concerted, anti-periplanar; competes with S<sub>N</sub>2.",
        ),
        box(
            "E1 mechanism",
            "Two steps: LG leaves (carbocation), then base removes β-H. Competes with S<sub>N</sub>1. Rearrangements possible.",
            "Same start as S<sub>N</sub>1 — product split depends on base / heat / nucleophile strength.",
            [
                "Tertiary substrates + protic solvent favour E1/S<sub>N</sub>1.",
                "Heat and weaker nucleophiles tilt toward elimination.",
                "Carbocation → possible rearrangements before alkene forms.",
            ],
            "E1 = carbocation then lose H<sup>+</sup>; shares conditions with S<sub>N</sub>1.",
        ),
        box(
            "E1cB mechanism",
            "Base removes an acidic β-H first (carbanion / enolate-like intermediate), then the leaving group departs. Needs anion-stabilising groups (β-carbonyl, nitro, sulfonyl).",
            "Proton off first, LG second — opposite order to E1.",
            [
                "Poor LG can still leave if the carbanion is very stable.",
                "D<sub>2</sub>O exchange at α-position before elimination is a clue.",
                "Common for β-halocarbonyl → α,β-unsaturated carbonyl.",
            ],
            "E1cB = remove acidic H first, then lose LG.",
        ),
        box(
            "Alkene orientation (Zaitsev vs Hofmann)",
            "Which β-H is removed decides which alkene forms. Zaitsev: more substituted alkene. Hofmann: less substituted — favoured by bulky bases or special LG (e.g. quaternary ammonium, Cope).",
            "Small base → usually Zaitsev; bulky base → more Hofmann.",
            [
                "Zaitsev: thermodynamic, more stable alkene.",
                "Hofmann: kinetic / steric approach to less hindered H.",
                "Always consider available β-hydrogens on each side.",
            ],
            "Zaitsev = more substituted; Hofmann = less substituted (bulky base).",
        ),
        box(
            "Pyrolytic elimination",
            "Heat-driven eliminations without added base in solution — e.g. ester pyrolysis, Cope elimination, xanthate (Chugaev) — often via cyclic syn transition states.",
            "Heat provides the energy; syn geometry often required (Ei mechanisms).",
            [
                "Ester pyrolysis → alkene + carboxylic acid (syn Ei).",
                "Important industrially (steam cracking is extreme pyrolysis of hydrocarbons).",
                "Stereochemistry: syn elimination contrasts with anti E2.",
            ],
            "Pyrolytic elimination = heat + often syn cyclic TS (Ei).",
        ),
    ],
}


def extract_div_end(html: str, start: int) -> int:
    """Given start index of <div ..., return index after matching </div>."""
    open_tag = html.find(">", start) + 1
    i = open_tag
    depth = 1
    while i < len(html) and depth:
        nxt_open = html.find("<div", i)
        nxt_close = html.find("</div>", i)
        if nxt_close < 0:
            raise ValueError("unbalanced div")
        if nxt_open != -1 and nxt_open < nxt_close:
            depth += 1
            i = nxt_open + 4
        else:
            depth -= 1
            i = nxt_close + len("</div>")
    return i


def main() -> None:
    html = PATH.read_text(encoding="utf-8")
    if MARKER in html:
        print("Already split — removing previous named-reaction blocks and re-inserting.")
        html = re.sub(
            rf"\s*{re.escape(MARKER)}.*?{re.escape(MARKER + '-end')}\s*",
            "\n",
            html,
            flags=re.DOTALL,
        )

    # Find each syllabus-unit by h2 number
    for unit_num, boxes in SPLITS.items():
        # Match unit header h2 starting with "N."
        pattern = rf'(<section class="syllabus-unit">\s*<div class="unit-header">\s*<h2>{unit_num}\..*?</h2>\s*</div>\s*)'
        m = re.search(pattern, html, re.DOTALL)
        if not m:
            print(f"WARN: unit {unit_num} header not found")
            continue
        # First noob-box after this header
        search_from = m.end()
        noob_start = html.find('<div class="noob-box">', search_from)
        if noob_start < 0 or noob_start > html.find("</section>", search_from):
            print(f"WARN: unit {unit_num} noob-box not found")
            continue
        noob_end = extract_div_end(html, noob_start)
        insert = f"\n        {MARKER}\n" + "".join(boxes) + f"        {MARKER}-end\n"
        html = html[:noob_end] + insert + html[noob_end:]
        print(f"Unit {unit_num}: inserted {len(boxes)} named beginner sections")

    # CSS class note is in style.css separately if needed
    PATH.write_text(html, encoding="utf-8")
    print(f"Wrote {PATH}")


if __name__ == "__main__":
    main()
