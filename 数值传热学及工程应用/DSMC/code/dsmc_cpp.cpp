#include "dsmc_cpp.h"

#include <cmath>

namespace {
constexpr double dt = 0.035;
constexpr double rate = 0.01625; // W * sigma * dt / cell volume, in demo units, sigma = pi*d^2
}

Simulation::Simulation()
{
    for (auto& p : particles_) {
        p.position = {columns * uniform(rng), rows * uniform(rng)};
        p.upper = p.position.y >= 1.5;
        p.velocity = {0.4 * normal(rng) + (p.upper ? 0.7 : -0.7),
                      0.4 * normal(rng), 0.4 * normal(rng)};
    }
}

std::vector<Collision> Simulation::step()
{
    std::vector<Collision> collisions;
    std::array<std::vector<int>, columns * rows> cells;
    for (int i = 0; i < int(particles_.size()); ++i) {
        auto& p = particles_[i];
        auto& x = p.position.x;
        auto& y = p.position.y;
        x += dt * p.velocity.x;
        y += dt * p.velocity.y;
        x -= columns * std::floor(x / columns); // wrap the line, x = -0,2 -> 5.8
        y -= rows * std::floor(y / rows);
        cells[int(x) + columns * int(y)].push_back(i);
    }

    for (const auto& cell : cells) {
        const int n = int(cell.size());
        if (n < 2) continue;
        Vec mean{};
        for (int i : cell) mean = mean + particles_[i].velocity;
        mean = mean * (1.0 / n); // calculate mean velocity per cell
        double energy = 0;
        for (int i : cell) {
            const Vec peculiar = particles_[i].velocity - mean;
            energy += peculiar.dot(peculiar);
        }
        // Elastic collisions conserve the peculiar kinetic energy.
        const double gMax = std::sqrt(2 * energy) * (1 + 1e-12);
        const int draws = int(0.5 * n * (n - 1) * rate * gMax + uniform(rng));
        std::uniform_int_distribution<int> first(0, n - 1), second(0, n - 2);
        for (int draw = 0; draw < draws; ++draw) {
            const int i = first(rng);
            int j = second(rng);
            if (j >= i) ++j;
            auto& a = particles_[cell[i]];
            auto& b = particles_[cell[j]];
            const Vec relative = a.velocity - b.velocity;
            const double g = std::sqrt(relative.dot(relative));
            if (uniform(rng) * gMax >= g) continue;
            const Vec center = (a.velocity + b.velocity) * 0.5;
            const Vec direction{normal(rng), normal(rng), normal(rng)};
            const Vec offset = direction * (0.5 * g / std::sqrt(direction.dot(direction)));
            a.velocity = center + offset;
            b.velocity = center - offset;
            collisions.push_back({cell[i], cell[j]});
        }
    }
    return collisions;
}
