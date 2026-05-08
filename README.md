# L1 Compartment Generation

Raw data and processing scripts for generating the neuropil compartment meshes
of the first-instar *Drosophila* larval (L1) connectome. Final compartment
meshes live in `L1_Compartment-Atlas`.

## Directory Structure

```
L1_Compartment-Generation/
  Scripts/                          # Processing and upload scripts
    cloud2mesh.m                    # Convert a synapse point cloud to an STL mesh
    Lin00_compilation.py            # Pull Lineage 00 neurons from CATMAID, prune by Strahler, save skeletons + point cloud
    Lin00_segmentation.m            # Batch-convert VNC Lineage 00 point clouds to STL meshes
    Lin00_upload.py                 # Upload smoothed Lineage 00 tract meshes to L1 CATMAID
  Brain_Synapse_Clouds/             # Synapse point clouds (.pcd) for central brain compartments
    AL/, IP/, LAL/, LON/, MB/
    SLP/, SMP/, TR/, VLP/, VMC/
  VNC_Segmentation/                 # Lineage 00 VNC tract segmentation data
    Lineage_00/                     # Per-tract point clouds (.pcd)
    Lineage_00_Meshes/              # Per-tract STL meshes (raw + smoothed)
    Lineage_00_EntryPoints.csv      # VNC entry point coordinates for Lineage 00
    Errors.txt                      # Runtime error log from Lin00_compilation.py
  Lineage00_Skeletons/              # Lineage 00 neuron morphologies (.swc)
```

## Script Order

1. `Lin00_compilation.py` — fetch neurons, prune tracts, save skeletons and complete-lineage point cloud
2. `Lin00_segmentation.m` — convert per-tract `.pcd` files to `.stl` meshes
3. `cloud2mesh.m` — single-file converter for central brain synapse clouds
4. `Lin00_upload.py` — upload smoothed tract meshes to L1 CATMAID

All scripts are run from the repository root.
