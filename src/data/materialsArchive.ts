export type MaterialOrderFilter = 'crystalline' | 'disordered' | 'composite';

export interface MaterialArchiveItem {
  id: string;
  name: string;
  category: string;
  orderBadge: string;
  orderFilter: MaterialOrderFilter;
  predictability: string;
  photo: string;
  photoAlt: string;
  examples: string;
  bonding: string;
  properties: string[];
  earthOrigin: string;
  earlyIdentification: string;
}

/**
 * Archive of Materials of Different Kinds
 * Add new materials here in the future to automatically populate the gallery in Unit 1.
 */
export const MATERIALS_ARCHIVE: MaterialArchiveItem[] = [
  {
    id: 'metals-alloys',
    name: 'Metals & Alloys',
    category: 'Metallic Solids',
    orderBadge: 'Polycrystalline Grid',
    orderFilter: 'crystalline',
    predictability: 'High inside each grain',
    photo: '/images/materials/metals-copper-iron.jpg',
    photoAlt: 'Native copper nugget beside a brushed steel block',
    examples: 'Copper (Cu), Iron (Fe), Gold (Au), Aluminum (Al), Bronze, Steel',
    bonding: 'Metallic bonding — positive ion cores immersed in a mobile sea of conduction electrons.',
    properties: [
      'Opaque with bright metallic luster (free electrons reflect visible light)',
      'Ductile and malleable (atomic planes slip over one another without shattering)',
      'High electrical and thermal conductivity (σ ~ 10⁶–10⁸ S/m)',
    ],
    earthOrigin:
      'Iron and nickel sank during planetary differentiation (~4.5 Ga) to form Earth’s core; hydrothermal fluids later concentrated copper, gold, and silver veins inside crustal fractures.',
    earlyIdentification:
      'Tested by Archimedes’ density/specific gravity, color, malleability under a hammer, flame tint (copper burns green-blue), and charcoal blowpipe smelting.',
  },
  {
    id: 'ionic-salts',
    name: 'Ionic Crystals & Evaporite Salts',
    category: 'Ionic Solids',
    orderBadge: 'Periodic 3D Crystal',
    orderFilter: 'crystalline',
    predictability: 'High (Textbook Crystals)',
    photo: '/images/materials/ionic-halite.jpg',
    photoAlt: 'Translucent cubic halite rock salt crystals showing 90-degree cleavage',
    examples: 'Halite (NaCl), Fluorite (CaF₂), Calcite (CaCO₃), Gypsum',
    bonding: 'Electrostatic attraction between alternating positive cations and negative anions.',
    properties: [
      'Brittle with razor-flat cleavage planes (shifting one plane brings like charges face-to-face)',
      'Electrical insulator when solid, conductive when melted or dissolved in water',
      'Often transparent with sharp geometric crystal habits (cubes, octahedra, rhombohedra)',
    ],
    earthOrigin:
      'Precipitated layer by layer over millions of years as ancient inland seas and salt lakes slowly evaporated under arid climates.',
    earlyIdentification:
      'Identified by taste (salinity), water solubility, perfect 90° cubic cleavage (Steno & Haüy), acid fizz test for carbonates, and bright yellow sodium flame test.',
  },
  {
    id: 'silicates-ceramics',
    name: 'Silicate Minerals & Oxide Ceramics',
    category: 'Mixed Covalent–Ionic Networks',
    orderBadge: 'Periodic Crystal',
    orderFilter: 'crystalline',
    predictability: 'High (Structured Lattice)',
    photo: '/images/materials/silicate-quartz-ceramic.jpg',
    photoAlt: 'Clear hexagonal quartz crystal cluster next to a white ceramic piece',
    examples: 'Quartz (SiO₂), Feldspar, Mica, Alumina (Al₂O₃), Porcelain',
    bonding: 'Strong directional Si–O or metal–oxygen tetrahedral and octahedral networks.',
    properties: [
      'Hard, rigid, and high-melting (> 1500 °C for quartz and alumina)',
      'Wide-bandgap electrical and thermal insulators',
      'Brittle; breaks along flat mica sheets or curved conchoidal quartz surfaces',
    ],
    earthOrigin:
      'Crystallized slowly from cooling silicate magma deep in Earth’s crust (pegmatites) or recrystallized under tectonic heat and pressure over tens of millions of years.',
    earlyIdentification:
      'Identified via Mohs scratch hardness (quartz scratches steel and glass), porcelain streak color, acid resistance, and optical double refraction under polarizers.',
  },
  {
    id: 'covalent-semiconductors',
    name: 'Covalent Networks & Semiconductors',
    category: 'Directional Covalent Solids',
    orderBadge: 'Single / Layered Crystal',
    orderFilter: 'crystalline',
    predictability: 'Very High (Pure Single Crystals)',
    photo: '/images/materials/covalent-silicon-graphite.jpg',
    photoAlt: 'Mirror-polished monocrystalline silicon wafer beside layered dark graphite',
    examples: 'Silicon (Si), Diamond (C), Graphite (C), Gallium Arsenide (GaAs)',
    bonding: 'Rigid shared-electron covalent bonds (sp³ tetrahedral networks or sp² honeycomb sheets).',
    properties: [
      'Extreme contrast by geometry: diamond is ultra-hard and insulating; graphite is soft, layered, and conductive',
      'Narrow electronic band gaps (e.g. Si Eg ≈ 1.1 eV) make conductivity tunable by temperature or doping',
      'High sound speed and thermal conductivity along stiff covalent bonds',
    ],
    earthOrigin:
      'Deep mantle pressures (> 4.5 GPa) compressed buried carbon into diamond and carried it up in kimberlite pipes; shallow crustal heating turned organic carbon into graphite.',
    earlyIdentification:
      'Lavoisier (1772) burned diamond inside a bell jar using a giant lens and collected pure CO₂—proving diamond and charcoal/graphite share the exact same chemical element: carbon.',
  },
  {
    id: 'amorphous-glasses',
    name: 'Amorphous Solids & Glasses',
    category: 'Non-Crystalline Glasses',
    orderBadge: 'Disordered / No Long-Range Order',
    orderFilter: 'disordered',
    predictability: 'Low at atomic scale (Statistical)',
    photo: '/images/materials/amorphous-obsidian-glass.jpg',
    photoAlt: 'Glossy black volcanic obsidian beside a clear optical glass prism',
    examples: 'Obsidian (volcanic glass), Window Glass, Fused Silica, Metallic Glasses',
    bonding: 'Locally bonded SiO₄ tetrahedra (short-range order), frozen before arranging into a repeating grid.',
    properties: [
      'Isotropic — physical properties look the same in every direction, unlike true crystals',
      'No sharp melting point; softens gradually over a glass-transition temperature range',
      'Fractures along smooth curved ripples (conchoidal fracture) rather than flat crystal planes',
    ],
    earthOrigin:
      'Formed when silica-rich lava erupted into cool air or water and quenched so rapidly that atoms had no time to migrate onto lattice sites.',
    earlyIdentification:
      'Distinguished from crystalline quartz by zero birefringence between crossed polarizers, lack of natural flat crystal faces, and broad X-ray halos instead of sharp spots.',
  },
  {
    id: 'polymers-organics',
    name: 'Polymers & Soft Organic Solids',
    category: 'Macromolecular Solids',
    orderBadge: 'Tangled Chains / Semi-Crystalline',
    orderFilter: 'disordered',
    predictability: 'Partial (Chain Conformation)',
    photo: '/images/materials/polymer-amber.jpg',
    photoAlt: 'Translucent golden fossilized amber resin beside translucent polymer pellets',
    examples: 'Natural Amber, Cellulose, Natural Rubber, Polyethylene, Nylon',
    bonding: 'Long covalent carbon backbones held together laterally by weak van der Waals or hydrogen bonds.',
    properties: [
      'Low density, low melting/softening temperatures, and high electrical insulation',
      'Viscoelastic or rubber-elastic behavior as tangled chains uncoil and slide',
      'Mixtures of folded crystalline lamellae embedded in amorphous tangles',
    ],
    earthOrigin:
      'Tree resins polymerized and fossilized over 10–100 million years into amber; ancient marine plankton and plants transformed under burial into hydrocarbons used for modern polymers.',
    earlyIdentification:
      'Early chemists combusted organic solids to weigh CO₂ and H₂O (Liebig’s elemental analysis), measured melting behavior, and tested electrostatic charging (amber = elektron in Greek!).',
  },
  {
    id: 'composites-rocks',
    name: 'Composite Rocks & Biological Solids',
    category: 'Multi-Phase Mixtures',
    orderBadge: 'Heterogeneous Composite',
    orderFilter: 'composite',
    predictability: 'Complex (Needs Phase Separation)',
    photo: '/images/materials/composite-granite.jpg',
    photoAlt: 'Cut polished speckled granite slab beside iridescent nacre shell',
    examples: 'Granite (Quartz + Feldspar + Mica), Wood, Bone, Nacre (Mother-of-Pearl)',
    bonding: 'Two or more distinct crystalline, amorphous, or polymeric phases interlocked together.',
    properties: [
      'Combines incompatible traits: hard brittle mineral plates glued by tough organic/mineral matrices',
      'Properties vary strongly from millimeter to millimeter across different visible grains',
      'Must be separated into individual pure mineral phases before crystal structure analysis makes sense',
    ],
    earthOrigin:
      'Granite crystallized slowly as multiple minerals competed inside cooling magma chambers; organisms evolved nacre and bone by templating aragonite/apatite crystals onto protein scaffolds.',
    earlyIdentification:
      'Miners crushed rocks and separated grains by panning/density, hand-picking under magnifying lenses, selective acid dissolution, and thin-section microscopy.',
  },
];
