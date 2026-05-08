#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Mar 28 18:46:27 2024

@author: @KandimallaPrat

Uploading the VNC Lin00 Tracts into L1 CATMAID
"""
# General Imports
import os
from glob import glob

# Connectome interface
import pymaid
# Analysis Package
import connectome_analysis

#------------------------------------------------------------------------------
version = 1

#------------------------------------------------------------------------------
# Read in the L1 CATMAID Information
http_user     = os.environ["L1_USERNAME"]
http_password = os.environ["L1_PASSWORD"]
api_token     = os.environ["L1_TOKEN"]
server        = os.environ["L1_SERVER"]

#------------------------------------------------------------------------------
# Connect to L1 CATMAID
larval_analysis = connectome_analysis.CATMAIDConnect(
							http_user,
							http_password,
							api_token,
							server)

#------------------------------------------------------------------------------
# Loading all the compartments at Level 2
files = glob("VNC_Segmentation/Lineage_00_Meshes/*_smoothed.stl")

# Reading json files
for file in files:
	# Load from stl
	vol = connectome_analysis.stl_to_navis(file)
	# Fix Normals 
	vol.fix_normals()
	# Get the name
	vol_name = file.split("/")[-1].split(".")[0]
	vol_name = vol_name.replace("_smoothed", "") 
	vol.name = vol_name
	# Adding PK tag
	name = f"PK_{vol_name}_v{version}"
	# Volume comments
	comment = f"PK version {float(version)} of {vol_name}"
	# Status
	print(f"Uploading {vol.name} to L1 CATMAID")
	# Upload the compartment
	pymaid.upload_volume(vol, name = name, comments = comment)
		
#------------------------------------------------------------------------------
# Finish Status
print("हो गया दोस्तों!")
