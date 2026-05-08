#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Mar 22 14:18:17 2024

@author: @KandimallaPrat

Tract segmentation by strahler method of Lineage 00.
This lineage entry point is used to define the posterior boundaries
of the MB, MX, LB, and VNC segments.

"""
# General Imports
import numpy as np
import os
from datetime import datetime

# Plotting
import plotly
import open3d as o3d

# Connectome interface
import navis
import pymaid

# Analysis Package
import connectome_analysis

#------------------------------------------------------------------------------
# Just a note for me
# presynapses  = T-bars
# postsynapses = PSDs
#------------------------------------------------------------------------------
# Read in the L1 CATMAID Information
http_user     = os.environ["L1_USERNAME"]
http_password = os.environ["L1_PASSWORD"]
api_token     = os.environ["L1_TOKEN"]
server        = os.environ["L1_SERVER"]

# Connect to CATMAID
larval_analysis = connectome_analysis.CATMAIDConnect(
									http_user,
									http_password,
									api_token,
									server)

#------------------------------------------------------------------------------
# Parameters
to_prune = slice(0, -1)
folder   = "VNC_Segmentation/Lineage_00"

#------------------------------------------------------------------------------
# Store Errors
error_path = "VNC_Segmentation/Errors.txt"

# Get the datetime information
now  = datetime.now()
info = now.strftime("%Y-%m-%d-%H-%M-%S")

# Write the runtime tag
with open(error_path, "a") as error_file:
	# Write this
	error_file.write(f"\nAnalysis run on {info}\n")
	error_file.write(f"\nto_prune : {to_prune}\n")

#------------------------------------------------------------------------------
# Find the neurons
neu_ids = pymaid.find_neurons(annotations = ["PK_Lin00"],
			      only_soma   = True,
			      intersect   = True)

# Get the neurons
neurons = pymaid.get_neurons(neu_ids)

# Try to run
try:
	# Reroot to soma
	neurons.reroot(neurons.soma, inplace = True)
	# Prune by strahler index
	tract = navis.prune_by_strahler(neurons, to_prune = to_prune)

except Exception as e:
	# Get the error time
	now    = datetime.now()
	e_info = now.strftime("%Y-%m-%d-%H-%M-%S")

	# Append to error time
	with open(error_path, "a") as error_file:
		error_file.write(f"\nError at : {e_info}")
		error_file.write(f"\n\t{e}")

	# Exit here
	raise

# Create a skeletons directory
if os.path.exists("Lineage00_Skeletons"):
	pass
else:
	os.mkdir("Lineage00_Skeletons")

# Save the skeletons
navis.write_swc(tract, "Lineage00_Skeletons", "/skel-{neuron.id}.swc")

# Get the nodes
nodes = np.array(tract.nodes[["x", "y", "z"]])

# Convert to PointCloud
pcd        = o3d.geometry.PointCloud()
pcd.points = o3d.utility.Vector3dVector(nodes)

# Sace the PointCloud
o3d.io.write_point_cloud(
		filename   = f"{folder}/Complete_Lineage_00_PointCloud.pcd",
		pointcloud = pcd,
		print_progress = True)

#--------------------------------------------------------------------------
# Status
print("हो गया दोस्तों!!!")
