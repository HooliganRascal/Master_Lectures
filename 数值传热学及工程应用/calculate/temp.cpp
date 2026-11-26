#include "temp.h"

#include <algorithm>
#include <cmath>

int TemperatureField::index(int row, int column) const {
    return row * nodeColumns_ + column;
}

double TemperatureField::at(int row, int column) const {
    return temperatures_[index(row, column)];
}

void TemperatureField::reset(int columns, int rows) {
    nodeColumns_ = columns + 1;
    nodeRows_ = rows + 1;
    temperatures_.assign(nodeColumns_ * nodeRows_, 75.0);

    for (int column = 1; column < columns; ++column) {
        temperatures_[index(0, column)] = top;
        temperatures_[index(rows, column)] = bottom;
    }
    for (int row = 1; row < rows; ++row) {
        temperatures_[index(row, 0)] = left;
        temperatures_[index(row, columns)] = right;
    }

    temperatures_[index(0, 0)] = 0.5 * (top + left);
    temperatures_[index(0, columns)] = 0.5 * (top + right);
    temperatures_[index(rows, 0)] = 0.5 * (bottom + left);
    temperatures_[index(rows, columns)] = 0.5 * (bottom + right);
}

TemperatureField::SolveResult TemperatureField::solve(
    Method method, double omega, int maxIterations, double tolerance
) {
    const bool jacobi = method == Method::Jacobi;
    std::vector<double> next;
    if (jacobi) {
        const double pi = std::acos(-1.0);
        // The lowest eigenvalue of the Jacobi iteration matrix before relaxation is -rho.
        const double rho = 0.5 * (std::cos(pi / (nodeColumns_ - 1))
                                + std::cos(pi / (nodeRows_ - 1)));
        if (omega >= 2.0 / (1.0 + rho)) {
            return {0, Status::Unstable};
        }
        next = temperatures_;
    }

    for (int iteration = 0; iteration < maxIterations; ++iteration) {
        auto &updated = jacobi ? next : temperatures_;
        double maxChange = 0.0;
        for (int row = 1; row < nodeRows_ - 1; ++row) {
            for (int column = 1; column < nodeColumns_ - 1; ++column) {
                const double average = 0.25 * (at(row - 1, column) + at(row + 1, column)
                                             + at(row, column - 1) + at(row, column + 1));
                const int position = index(row, column);
                const double previous = temperatures_[position];
                const double temperature = previous + omega * (average - previous);
                updated[position] = temperature;
                maxChange = std::max(maxChange, std::abs(temperature - previous));
            }
        }
        if (jacobi) {
            temperatures_.swap(next);
        }
        if (maxChange < tolerance) {
            return {iteration + 1, Status::Converged};
        }
    }
    return {maxIterations, Status::IterationLimit};
}
