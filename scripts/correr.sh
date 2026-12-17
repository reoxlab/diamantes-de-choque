# Desde la raíz, usa la versión de OpenFOAM instalada y conserva los tiempos.
set -e
source /opt/openfoam${1:-13}/etc/bashrc
python3 scripts/caso.py
cd casos/campana
blockMesh > log.malla
checkMesh > log.check
foamRun > log.solver
