from openmm import app, unit
from openmm import LangevinMiddleIntegrator

# 1) Load a small peptide structure
pdb = app.PDBFile("small_peptide.pdb")

# 2) Choose a protein force field
forcefield = app.ForceField(
    "amber14/protein.ff14SB.xml",
    "amber14/tip3p.xml"
)

# 3) Build the OpenMM system
system = forcefield.createSystem(
    pdb.topology,
    nonbondedMethod=app.PME,
    nonbondedCutoff=1.0 * unit.nanometer,
    constraints=app.HAngles,
    rigidWater=True,
    ewaldErrorTolerance=1e-5
)

# 4) Define the integrator
integrator = LangevinMiddleIntegrator(
    300 * unit.kelvin,
    1.0 / unit.picosecond,
    2.0 * unit.femtosecond
)

# 5) Create the simulation object
simulation = app.Simulation(pdb.topology, system, integrator)
simulation.context.setPositions(pdb.positions)

# 6) Minimize the structure
print("Minimizing...")
simulation.minimizeEnergy(maxIterations=500)

# 7) Add trajectory and energy output
simulation.reporters.append(
    app.DCDReporter("peptide_trajectory.dcd", 100)
)
simulation.reporters.append(
    app.StateDataReporter(
        "md_output.txt",
        100,
        step=True,
        time=True,
        potentialEnergy=True,
        kineticEnergy=True,
        temperature=True,
        speed=True,
        totalEnergy=True
    )
)

# 8) Run a short MD production step
print("Running MD...")
simulation.step(5000)  # 5,000 steps; ~10 ps with 2 fs timestep
print("Finished.")