#ifndef TEMP_H
#define TEMP_H

#include <vector>

class TemperatureField {
public:
    static constexpr double top = 50.0;
    static constexpr double bottom = 50.0;
    static constexpr double left = 100.0;
    static constexpr double right = 100.0;

    enum class Method { Jacobi, GaussSeidel };
    enum class Status { Converged, IterationLimit, Unstable };

    struct SolveResult {
        int iterations;
        Status status;
    };

    void reset(int columns, int rows);
    int nodeColumns() const { return nodeColumns_; }
    int nodeRows() const { return nodeRows_; }
    double at(int row, int column) const;
    SolveResult solve(Method method, double omega, int maxIterations, double tolerance);

private:
    int nodeColumns_ = 0;
    int nodeRows_ = 0;
    std::vector<double> temperatures_;

    int index(int row, int column) const;
};

#endif
