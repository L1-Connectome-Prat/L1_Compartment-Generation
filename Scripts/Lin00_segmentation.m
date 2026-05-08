%% MATLAB Lineage Tract Meshes
% Creating 3D meshes for point clouds corresponding VNC Lineage Tracts:
% Replacement for python's open3d implementation for surface mesh
% reconstruction.
clear 
clc

% Suppressing all warning
warning("off","all")
warning

%% Parameter Setting
% Alpha Parameter for alphaShape
alpha   = 675;
% Jitter to create an artificially higher number of points really close by
jitter  = 1000;
% How densely to jitter the points
density = 125;

% Number of smoothing iterations for Taubin Method
numIterations = 25;

%% Specifying working folders
tractStructs = dir("VNC_Segmentation/Lineage_00/*.pcd");

% Initialize an empty cell array to hold the full paths
filePaths = cell(size(tractStructs, 1), 1);

% Construct full paths to the files
for k = 1:length(tractStructs)
    filePaths{k} = fullfile(tractStructs(k).folder, tractStructs(k).name);
end

%% Looping over each folder 
parfor (i = 3:length(filePaths), 20)
    % Status
    cloudPath = filePaths{i};
    fprintf("\nWorking on %s\n", cloudPath)

    % Generate Shape 
    [shp, bf, P] = generateShapeFromCloud(cloudPath, ...
                                          jitter, ...
                                          density, ...
                                          alpha);

    % Filename to save
    [~, fname, ~] = fileparts(cloudPath);
    alphaName     = fullfile("VNC_Segmentation", "Lineage_00_Meshes", fname + ".stl");

    % Write the STL
    stlwrite(triangulation(bf, P), alphaName);

    % Smoothing the Mesh
    smoothVol = smoothSTL(alphaName, numIterations)

end

%% Display Status
disp("हो गया दोस्तों!!!")
