#ifndef DSMC_CPP_H
#define DSMC_CPP_H

#include <array>
#include <random>
#include <vector>

struct Vec {
    double x, y, z = 0;
    Vec operator+(Vec b) const { return {x + b.x, y + b.y, z + b.z}; }
    Vec operator-(Vec b) const { return {x - b.x, y - b.y, z - b.z}; }
    Vec operator*(double k) const { return {x * k, y * k, z * k}; }
    double dot(Vec b) const { return x * b.x + y * b.y + z * b.z; }
};

inline constexpr int columns = 6;
inline constexpr int rows = 3;

struct Particle {
    Vec position, velocity;
    bool upper;
};

struct Collision {
    int first, second;
};

class Simulation {
private:
    std::mt19937 rng{17}; // random number, seed:17
    std::uniform_real_distribution<double> uniform; // uniform distribution, 0-1
    std::normal_distribution<double> normal; // Gauss distribution, sigma=1, mu=0
    std::array<Particle, 144> particles_{};

public:
    Simulation();
    const std::array<Particle, 144>& particles() const { return particles_; }
    std::vector<Collision> step();
};

#endif
