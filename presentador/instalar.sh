#!/bin/bash
# Instala SadTalker (Apache-2.0) en ~/SadTalker con Python 3.10 y sus pesos (releases de GitHub). ~3 GB, ~5 min.
set -e
command -v uv >/dev/null || pip install -q --break-system-packages uv
D=${SADTALKER:-$HOME/SadTalker}
[ -d "$D" ] || git clone -q --depth 1 https://github.com/OpenTalker/SadTalker.git "$D"
cd "$D"
[ -d .venv ] || uv venv -q -p 3.10 .venv
uv pip install -q -p .venv/bin/python "torch==2.1.2" "torchvision==0.16.2" numpy==1.23.4 face_alignment==1.3.5 imageio==2.19.3 \
  imageio-ffmpeg==0.4.7 librosa==0.9.2 numba resampy==0.3.1 pydub==0.25.1 scipy==1.10.1 kornia==0.6.8 tqdm yacs==0.1.8 pyyaml \
  joblib==1.1.0 scikit-image==0.19.3 basicsr==1.4.2 facexlib==0.3.0 gfpgan av safetensors "setuptools<70"
mkdir -p checkpoints gfpgan/weights
for f in mapping_00109-model.pth.tar mapping_00229-model.pth.tar SadTalker_V0.0.2_256.safetensors; do
  [ -s checkpoints/$f ] || curl -sL -o checkpoints/$f https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/$f & done
cd gfpgan/weights
for u in https://github.com/xinntao/facexlib/releases/download/v0.1.0/alignment_WFLW_4HG.pth \
         https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_Resnet50_Final.pth \
         https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.4.pth \
         https://github.com/xinntao/facexlib/releases/download/v0.2.2/parsing_parsenet.pth; do
  [ -s "$(basename $u)" ] || curl -sLO $u & done
wait
python3 -c "import edge_tts" 2>/dev/null || pip install -q --break-system-packages edge-tts
echo "SadTalker listo en $D"
