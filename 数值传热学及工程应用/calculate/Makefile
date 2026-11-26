QT ?= Qt6
CXXFLAGS ?= -O2 -Wall -Wextra

.PHONY: build run

build: heatmap

heatmap: temp.cpp show.cpp temp.h
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) -std=c++17 -fPIC $(shell pkg-config --cflags $(QT)Widgets) temp.cpp show.cpp $(LDFLAGS) -o $@ $(shell pkg-config --libs $(QT)Widgets) $(LDLIBS)

run: build
	./heatmap
