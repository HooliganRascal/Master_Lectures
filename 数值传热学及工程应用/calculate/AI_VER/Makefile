# build:
# 	g++ -std=c++17 -O2 -fPIC ai.cpp -o HeatMap $(pkg-config --cflags --libs Qt6Widgets)

# ===== Qt5（把 Qt6 换成 Qt5 即可）=====
# g++ -std=c++17 -O2 -fPIC main.cpp -o HeatMap \
#     $(pkg-config --cflags --libs Qt5Widgets)
# run:
# 	./ai
# Makefile
QT      ?= Qt6
CXX     ?= g++
CXXFLAGS = -std=c++17 -O2 -fPIC -Wall

PKG_CFLAGS = $(shell pkg-config --cflags $(QT)Widgets)
PKG_LIBS   = $(shell pkg-config --libs $(QT)Widgets)

ai: ai.cpp
	$(CXX) $(CXXFLAGS) $(PKG_CFLAGS) ai.cpp -o $@ $(PKG_LIBS)

clean:
	rm -f ai
