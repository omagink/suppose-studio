#!/bin/bash
# Fetch CC0 Quaternius assets (via public GitHub mirrors) into ~/.suppose/cc0
set -e
C=~/.suppose/cc0; mkdir -p $C/glb /tmp/cc0src && cd /tmp/cc0src
[ -d quaternius-showcase ] || git clone -q --filter=blob:none --no-checkout --depth 1 https://github.com/trebeljahr/quaternius-showcase
(cd quaternius-showcase && git sparse-checkout init --no-cone && git sparse-checkout set '/public/glb/modular_men/' '/public/glb/modular_women/' '/public/glb/animals_pack/' '/public/glb/house_interior_pack/' '/public/glb/street_pack/' '/public/glb/buildings_pack_3/' '/public/glb/survival_pack/Phone.glb' && git checkout -q HEAD)
[ -d tilakverse-assets ] || git clone -q --filter=blob:none --no-checkout --depth 1 https://github.com/tilakpatell/tilakverse-assets
(cd tilakverse-assets && git sparse-checkout init --no-cone && git sparse-checkout set '/quaternius/universal-animation-library/Unreal-Godot/UAL1.glb' '/quaternius/universal-animation-library/License.txt' && git checkout -q HEAD)
[ -d ubc ] || git clone -q --filter=blob:none --no-checkout --depth 1 https://github.com/kirbycope/godot-3d-player-controller-v2 ubc
(cd ubc && git sparse-checkout init --no-cone && git sparse-checkout set '/assets/universal_base_characters/' && git checkout -q HEAD)
ln -sfn /tmp/cc0src/ubc/assets/universal_base_characters $C/ubc
ln -sf /tmp/cc0src/tilakverse-assets/quaternius/universal-animation-library/Unreal-Godot/UAL1.glb $C/UAL1.glb
for d in /tmp/cc0src/quaternius-showcase/public/glb/*; do ln -sfn $d $C/glb/$(basename $d); done
echo "assets in $C"
