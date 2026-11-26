#include "dsmc_cpp.h"

#include <algorithm>
#include <cmath>
#include <cstdio>

namespace {
constexpr int width = 1200, height = 648;
constexpr int frames = 600, fade = 16;

struct Flash {
    Vec a, b;
    int frame;
};

using Color = std::array<unsigned char, 3>;
constexpr Color gold{255, 194, 87};

class Canvas {
    std::vector<unsigned char> pixels = std::vector<unsigned char>(width * height * 3);

public:
    void rectangle(int left, int top, int right, int bottom, Color color)
    {
        for (int y = top; y < bottom; ++y)
            for (int x = left; x < right; ++x)
                blend(x, y, color, 1);
    }

    // A zero-length segment draws a disk. A positive inner radius draws a ring.
    void stroke(Vec a, Vec b, double radius, Color color, double opacity = 1,
                double inner = 0)
    {
        const Vec axis = b - a;
        const double lengthSquared = axis.dot(axis);
        const int left = std::max(24, int(std::floor(std::min(a.x, b.x) - radius - 1)));
        const int right = std::min(1175, int(std::ceil(std::max(a.x, b.x) + radius + 1)));
        const int top = std::max(36, int(std::floor(std::min(a.y, b.y) - radius - 1)));
        const int bottom = std::min(611, int(std::ceil(std::max(a.y, b.y) + radius + 1)));
        for (int y = top; y <= bottom; ++y) {
            for (int x = left; x <= right; ++x) {
                const Vec delta = Vec{x + 0.5, y + 0.5} - a;
                const double fraction = lengthSquared > 0
                    ? std::clamp(delta.dot(axis) / lengthSquared, 0.0, 1.0) : 0;
                const Vec radial = delta - axis * fraction;
                const double distance = std::sqrt(radial.dot(radial));
                double coverage = std::clamp(radius + 0.5 - distance, 0.0, 1.0);
                if (inner > 0)
                    coverage *= std::clamp(distance - inner + 0.5, 0.0, 1.0);
                blend(x, y, color, opacity * coverage);
            }
        }
    }

    bool write() const
    {
        return std::fwrite(pixels.data(), 1, pixels.size(), stdout) == pixels.size();
    }

private:
    void blend(int x, int y, Color color, double alpha)
    {
        const auto offset = (y * width + x) * 3;
        for (int channel = 0; channel < 3; ++channel) {
            auto& pixel = pixels[offset + channel];
            pixel = static_cast<unsigned char>(pixel + alpha * (color[channel] - pixel) + 0.5);
        }
    }
};

Vec screen(Vec p) { return {24 + 192 * p.x, 612 - 192 * p.y}; }

} // namespace

int main()
{
    Simulation simulation;
    const auto& particles = simulation.particles();
    Canvas background;
    background.rectangle(0, 0, width, height, {16, 24, 37});
    background.rectangle(24, 36, 1176, 612, {23, 36, 54});
    for (int i = 0; i <= columns; ++i)
        background.stroke(screen({double(i), 0}), screen({double(i), rows}),
                          0.8, {83, 110, 137});
    for (int i = 0; i <= rows; ++i)
        background.stroke(screen({0, double(i)}), screen({columns, double(i)}),
                          0.8, {83, 110, 137});

    std::array<int, 144> lastHit;
    lastHit.fill(-fade);
    Canvas canvas;
    std::vector<Flash> flashes;
    for (int frame = 0; frame < frames; ++frame) {
        for (const auto& pair : simulation.step()) {
            lastHit[pair.first] = lastHit[pair.second] = frame;
            flashes.push_back({screen(particles[pair.first].position),
                               screen(particles[pair.second].position), frame});
        }

        canvas = background;
        for (const auto& p : particles) {
            const auto point = screen(p.position);
            canvas.stroke(point, point, 4, p.upper ? Color{78, 219, 210} : Color{158, 174, 255});
        }
        flashes.erase(std::remove_if(flashes.begin(), flashes.end(), [frame](const Flash& flash) {
            return frame - flash.frame >= fade;
        }), flashes.end());
        for (const auto& flash : flashes)
            canvas.stroke(flash.a, flash.b, 0.9, gold, 0.85 * (1.0 - double(frame - flash.frame) / fade));
        for (std::size_t i = 0; i < particles.size(); ++i) {
            const double opacity = 1.0 - double(frame - lastHit[i]) / fade;
            const auto point = screen(particles[i].position);
            if (opacity > 0) canvas.stroke(point, point, 7.5, gold, opacity, 5.5);
        }
        if (!canvas.write()) return 1;
    }
    return std::fflush(stdout) == 0 ? 0 : 1;
}
