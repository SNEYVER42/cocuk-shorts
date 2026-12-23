#!/bin/bash
# GitHub Actions kurulumu. ffmpeg apt yerine pip'ten gelir: apt sunucusu bir parçayı 5,5 dakika bekletmişti (23.12.2026).
set -e
pip install -q numpy cairocffi opencv-python-headless pillow imageio-ffmpeg
sudo ln -sf "$(python -c 'import imageio_ffmpeg as i; print(i.get_ffmpeg_exe())')" /usr/local/bin/ffmpeg
ldconfig -p | grep -q libcairo.so.2 || { sudo apt-get update -qq; sudo apt-get install -y -qq libcairo2; }
