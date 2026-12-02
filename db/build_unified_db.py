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
CREATE TABLE invariants_core (inv_key TEXT PRIMARY KEY, value_num REAL, domain TEXT, description TEXT, repo_source TEXT);
CREATE TABLE mobius_cells (cell_id INTEGER PRIMARY KEY, phase INTEGER, mod_4 INTEGER, direction INTEGER, entropy_arrow INTEGER, next_unpack INTEGER, next_archive INTEGER, turns_to_close INTEGER, closed INTEGER, cache_line_pair INTEGER);
CREATE TABLE m504_state_manifold (tick_id INTEGER PRIMARY KEY, cell_id INTEGER REFERENCES mobius_cells(cell_id), z7_phase INTEGER, k21_staccato INTEGER, k24_legato INTEGER, omega_reset_flag INTEGER, omega_cumulative INTEGER, ring_angle_deg REAL, satellite_angle_deg REAL);
CREATE TABLE fano_octonion_triads (triad_id INTEGER PRIMARY KEY, a_idx INTEGER, b_idx INTEGER, c_idx INTEGER, f7_quad_mask TEXT, geometric_line TEXT);
CREATE TABLE duality_bridges (bridge_id INTEGER PRIMARY KEY AUTOINCREMENT, information_pole TEXT, operator_symbol TEXT, gravitation_pole TEXT, invariant_anchor TEXT);
""")

invariants = [
    ("Z7", 7, "Algebra / CPU", "Cyclic group order 7 & 7 imaginary octonion units", "Da-Vinchi-Gaudi"),
    ("k21", 21, "Mechanics / Thermo", "Staccato pulse counter, 21 active teeth, cold core 21 mm", "Da-Vinchi-Gaudi"),
    ("k24", 24, "Mechanics / Thermo", "Legato duration counter, 24 separator windows, 24 swirl nozzles", "Gaudi-Vortex-Thermodynamics"),
    ("G168", 168, "Symmetry / Vortex", "Order of PSL(2,7), satellite teeth, Onsager T<0 vortex filaments", "Da-Vinchi-Gaudi"),
    ("M504", 504, "Macro-Cycle", "Full closure 504 = 168*3 = 7*72, internal ring teeth", "Da-Vinchi-Gaudi"),
    ("OMEGA_72", 72, "Wheel Algebra", "Carlstrom 0/0 = Omega phase resets per macro-cycle", "Information-i-Gravitation"),
    ("TILT_DEG", 12.0, "Geometry / Thermo", "Gaudi catenary arch axial tilt & swirl injection angle", "Gaudi-Vortex-Thermodynamics"),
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

    phase = (t % 7) + 1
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
    ("cell !i unpack (direction=0, parity=0)", "!i", "Radial expansion & cold core separation (k21 = 21)", "21 : 24 Whole-Tone Ratio"),
    ("cell !i archive (direction=1, parity=1)", "!i", "Gravitational / Onsager T<0 vortex condensation (G168)", "168 PSL(2,7) Symmetry"),
    ("Carlstrom Wheel Zeroity (0/0 = Omega)", "!i", "Conformal backlash reversal zone (0.3571 deg / 11.9 um)", "72 Omega Resets / M504"),
    ("Branchless x86-64 step_cell (32B x 2 = 64B L1)", "!i", "Catenary arch 12 deg precession without locking", "y = a * cosh(x/a)"),
]
cur.executemany("INSERT INTO duality_bridges (information_pole, operator_symbol, gravitation_pole, invariant_anchor) VALUES (?, ?, ?, ?)", bridges)

conn.commit()
conn.close()

summary = {"project": "Information !i Gravitation", "author": "Sergey Loginov (ORCID: 0009-0004-1837-2053)", "mobius_cell_size_bytes": 32, "total_cells_m504": 504, "l1_cache_lines_64b": 252, "binary_dump": BIN_CELLS_PATH, "sqlite_db": DB_PATH}
with open(JSON_PATH, "w", encoding="utf-8") as jf:
    json.dump(summary, jf, indent=2)

print(f"DB built: {DB_PATH} | Binary cells dump: {BIN_CELLS_PATH} ({len(binary_blob)} bytes)")
