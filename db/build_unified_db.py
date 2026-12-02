import json
import os
import sqlite3
import struct

DB_PATH = "db/information_gravitation.db"
JSON_PATH = "db/unified_knowledge_graph.json"
BIN_CELLS_PATH = "db/mobius_cells_504.bin"

os.makedirs("db", exist_ok=True)
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.executescript("""
PRAGMA foreign_keys = ON;
CREATE TABLE repositories_registry (
    repo_id INTEGER PRIMARY KEY AUTOINCREMENT,
    repo_name TEXT UNIQUE NOT NULL,
    duality_motto TEXT NOT NULL,
    visibility TEXT NOT NULL,
    primary_lang TEXT NOT NULL,
    architectural_layer TEXT NOT NULL
);
CREATE TABLE invariants_core (inv_key TEXT PRIMARY KEY, value_num REAL, domain TEXT, description TEXT, repo_source TEXT);
CREATE TABLE mobius_cells (cell_id INTEGER PRIMARY KEY, phase INTEGER, mod_4 INTEGER, direction INTEGER, entropy_arrow INTEGER, next_unpack INTEGER, next_archive INTEGER, turns_to_close INTEGER, closed INTEGER, cache_line_pair INTEGER);
CREATE TABLE m504_state_manifold (tick_id INTEGER PRIMARY KEY, cell_id INTEGER REFERENCES mobius_cells(cell_id), z7_phase INTEGER, k21_staccato INTEGER, k24_legato INTEGER, omega_reset_flag INTEGER, omega_cumulative INTEGER, ring_angle_deg REAL, satellite_angle_deg REAL);
CREATE TABLE fano_octonion_triads (triad_id INTEGER PRIMARY KEY, a_idx INTEGER, b_idx INTEGER, c_idx INTEGER, f7_quad_mask TEXT, geometric_line TEXT);
CREATE TABLE duality_bridges (bridge_id INTEGER PRIMARY KEY AUTOINCREMENT, information_pole TEXT, operator_symbol TEXT, gravitation_pole TEXT, invariant_anchor TEXT, linked_repos TEXT);
""")

repos = [
    ("Information-i-Gravitation", "Sapiens !i Homo", "Public", "HTML/SQLite/ASM", "0. Unified Meta-Database & M504 Web Explorer"),
    ("Euler-Kernel", "Staccato !¡ Legato", "Public", "Python", "1. Core Mathematical Kernel (21:24 Whole-Tone)"),
    ("Euler-Kernel-Lean4", "Formal Verification", "Public", "Lean 4", "1. Formal Proof Kernel"),
    ("OctoVec", "Fano-Octonion & Klein Bottle AVX2", "Public", "x86-64 AVX2", "2. Vector Search Engine on Fano Plane"),
    ("FractalKlein", "Klein Quartic PSL(2,7)", "Public", "Assembly", "2. Fractal Symmetry & Group G168"),
    ("Da-Vinchi-Gaudi", "sagrada !i familia", "Public", "HTML/Python/ASM", "3. Spherical Gear 504:168:24 & Catenary Arch"),
    ("Spherical-Gear", "Spherical Kinematics", "Private", "Python", "3. Private Spherical Gearing Prototype"),
    ("Mechanics", "liquid !i puzzle", "Public", "Assembly", "3. Low-Level Hydro-Mechanical Assembly"),
    ("Gaudi-Vortex-Thermodynamics", "the hot !i cool down", "Public", "Python", "4. Ranque-Hilsch 21:24 & Onsager T<0 Vortex"),
    ("Quantum-Field", "Staccato !¡ Legato", "Public", "Python", "5. Octonionic Lattice QFT & Spin(8) Triality"),
    ("mc2-hv", "half of eternity", "Public", "Theory/Code", "5. Mass-Frequency Equivalence (mc^2 !i hv)"),
    ("Goryunov-Hawking-Universe", "Spheres Music !i Planck Meander", "Public", "HTML", "6. Cosmology, Hawking Radiation & Planck Meander"),
    ("Homo-Sapiens", "in !i yan", "Public", "Python", "7. Bio-Cognitive Observer (504h, 72 bpm, 24 vertebrae)"),
    ("Info-Field", "Memory !i Rapidity", "Public", "Python/SVG", "5. Topological Information Field & [7,4,3] Fano-Hamming"),
    ("Information", "Memory !i Rapidity", "Public", "Theory/Code", "7. Cognitive Memory vs. Processing Rapidity"),
    ("Tactile-Dissonance", "Acoustic / Tactile", "Private", "Python", "7. Acoustic & Tactile Whole-Tone Dissonance"),
    ("C-iE-i", "Mobius Chess", "Private", "HTML", "8. Topological Game Engine on Mobius Strip"),
    ("ma555ter", "Euler Kernel Group", "Public", "Markdown", "9. Organization & Author Profile"),
    ("redesigned-lamp", "Hardware Sketch", "Public", "Design", "9. Auxiliary Hardware Design"),
]
cur.executemany("INSERT INTO repositories_registry (repo_name, duality_motto, visibility, primary_lang, architectural_layer) VALUES (?, ?, ?, ?, ?)", repos)

invariants = [
    ("Z7", 7, "Algebra / CPU / Bio", "Cyclic group Z7, 7 Fano lines, 7 cervical vertebrae", "OctoVec / Da-Vinchi-Gaudi"),
    ("k21", 21, "Mechanics / Thermo / QFT", "Staccato pulse, 21 active teeth, cold core 21 mm, dim(so(7))", "Euler-Kernel / Quantum-Field"),
    ("k24", 24, "Mechanics / Thermo / Bio", "Legato duration, 24 windows, 24 nozzles, 24 vertebrae, 24h day", "Da-Vinchi-Gaudi / Homo-Sapiens"),
    ("G168", 168, "Symmetry / Vortex / Time", "|PSL(2,7)|, satellite teeth, 168 Onsager vortices, 168h week", "FractalKlein / Gaudi-Vortex-Thermodynamics"),
    ("M504", 504, "Macro-Cycle", "Full closure 504 = 168*3 = 21*24, ring teeth, 504h bio-cycle", "Information-i-Gravitation"),
    ("OMEGA_72", 72, "Wheel Algebra / Cardiac", "Carlstrom 0/0 = Omega instanton resets, 72 bpm human heart rate", "Quantum-Field / Homo-Sapiens"),
    ("TILT_DEG", 12.0, "Geometry / Thermo / Spine", "Gaudi catenary arch tilt, swirl injection angle, pelvic tilt", "Da-Vinchi-Gaudi / Homo-Sapiens"),
]
cur.executemany("INSERT INTO invariants_core VALUES (?, ?, ?, ?, ?)", invariants)

omega_cum = 0
binary_blob = bytearray()
for t in range(504):
    z7 = t % 7
    k21 = t % 21
    k24 = t % 24
    omega_flag = 1 if (z7 == 0 and t > 0) else 0
    if omega_flag:
        omega_cum += 1
    phase = z7 + 1
    mod_4 = phase & 3
    direction = t & 1
    entropy_arrow = (t // 7) & 1
    next_unpack = (t + 1) % 504
    next_archive = (t * 3) % 504
    turns_to_close = 7 - z7
    closed = 0
    binary_blob.extend(struct.pack("<8I", phase, mod_4, direction, entropy_arrow, next_unpack, next_archive, turns_to_close, closed))
    cur.execute("INSERT INTO mobius_cells VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (t, phase, mod_4, direction, entropy_arrow, next_unpack, next_archive, turns_to_close, closed, t // 2))
    cur.execute("INSERT INTO m504_state_manifold VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", (t, t, z7, k21, k24, omega_flag, omega_cum, round(t * (360.0 / 504.0), 6), round(((t * 3) % 504) * (360.0 / 504.0), 6)))

with open(BIN_CELLS_PATH, "wb") as bf:
    bf.write(binary_blob)

lines_desc = ["Inscribed circle", "Median 1", "Median 2", "Median 3", "Triangle side 1", "Triangle side 2", "Triangle side 3"]
for k in range(7):
    cur.execute("INSERT INTO fano_octonion_triads VALUES (?, ?, ?, ?, ?, ?)", (k, (1 + k) % 7, (2 + k) % 7, (4 + k) % 7, "0x16", lines_desc[k]))

bridges = [
    ("Memory (unpack / Staccato k21)", "!i", "Rapidity (archive / Legato k24)", "21 : 24 Whole-Tone", "Information / Euler-Kernel"),
    ("Quantum Frequency (h*nu)", "!i", "Gravitational Mass (m*c^2)", "Half of Eternity Equivalence", "mc2-hv / Goryunov-Hawking-Universe"),
    ("Boson (+1 / Wake 16h)", "!i", "Fermion (-1 / Sleep 8h)", "64B L1 Mobius Doublet", "Quantum-Field / Homo-Sapiens"),
    ("Fano AVX2 Vector (0x16)", "!i", "Klein Quartic PSL(2,7) (168)", "G168 Symmetry Closure", "OctoVec / FractalKlein"),
    ("Fano-Hamming [7,4,3] Self-Correction", "!i", "Landauer-Carlstrom Zero-Dissipation (72 Omega)", "v_g / c = 21/24 = 7/8", "Info-Field / Information"),
    ("Carlstrom 0/0 = Omega (72)", "!i", "Conformal Backlash & 72 bpm Pulse", "72 Resets / M504", "Da-Vinchi-Gaudi / Homo-Sapiens"),
]
cur.executemany("INSERT INTO duality_bridges (information_pole, operator_symbol, gravitation_pole, invariant_anchor, linked_repos) VALUES (?, ?, ?, ?, ?)", bridges)

conn.commit()
conn.close()

summary = {
    "project": "Information !i Gravitation (Euler Kernel Group)",
    "author": "Sergey Loginov (ORCID: 0009-0004-1837-2053)",
    "total_repositories_integrated": len(repos),
    "mobius_cell_size_bytes": 32,
    "total_cells_m504": 504,
    "l1_cache_lines_64b": 252,
}
with open(JSON_PATH, "w", encoding="utf-8") as jf:
    json.dump(summary, jf, indent=2)

print(f"Unified DB rebuilt with all {len(repos)} repositories: {DB_PATH}")
