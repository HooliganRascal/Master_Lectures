CXXFLAGS ?= -std=c++17 -O2 -Wall -Wextra
VIDEO ?= dsmc_cpp.mp4

.PHONY: build run

build: dsmc_cpp

dsmc_cpp: dsmc_cpp.cpp show_cpp.cpp dsmc_cpp.h
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) dsmc_cpp.cpp show_cpp.cpp -o $@

run: build
	bash -o pipefail -c './dsmc_cpp | ffmpeg -hide_banner -loglevel error -y -f rawvideo -pixel_format rgb24 -video_size 1200x648 -framerate 60 -i - -c:v libx264 -pix_fmt yuv420p -movflags +faststart "$(VIDEO)"'
