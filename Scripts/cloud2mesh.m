%% MATLAB Compile Synapse PointClouds to meshes
% Creating 3D meshes for point clouds corresponding to Prat's Compartments
clear 
clc

% Suppressing all warning
warning("off","all")
warning

%% Parameter Setting
% Alpha Parameter for alphaShape
alpha   = 1200;
%alpha   = "auto";
% Jitter to create an artificially higher number of points really close by
%jitter  = 120; 
jitter  = 750; 
% How densely to jitter the points
density = 4; % For Compartments
%density = 1; % For Central Brain Synapses

% Number of smoothing iterations 
numIterations = 15;

% Taubin Smoothing
scaleFactor = [0.55, -0.59];
extraSmooth = 11;
sizeFactor  = 1;

%% Point Cloud Path
%cloudPath = "Brain_Synapse_Clouds/LAL/LALm_Left.pcd";
%cloudPath = "Figures/LAL_Isolation/BAmv12-R_LAL_Tract_PointCloud.pcd";
cloudPath = "Synapses/Central_Brain_wCommissure_wide.pcd";

%% Run the Meshing
fprintf("\nWorking on %s\n", cloudPath)

% Parse the Name
name = strsplit(cloudPath, ".");
name = name(1);
alphaName = strcat(name, ".stl"); 

% Replace the Hartenstein Tag
alphaName = replace(alphaName, "Brain_Synapse_Clouds", "Brain_Synapse_Meshes");
%alphaName = replace(alphaName, "PointCloud", "Mesh");

% Generate Shape 
[shp, bf, P] = generateShapeFromCloud(cloudPath, ...
                                      jitter, ...
                                      density, ...
                                      alpha);

% Write the STL
stlwrite(triangulation(bf, P), alphaName);

% Smoothing the Mesh
%smoothVol = smoothSTL(alphaName, numIterations, scaleFactor);
smoothVol = smoothSTLTaubin(alphaName, numIterations, ...
    scaleFactor, sizeFactor, extraSmooth);

%% Display Status
disp("हो गया दोस्तों!!!")
