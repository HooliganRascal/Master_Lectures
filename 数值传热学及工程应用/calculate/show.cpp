#include "temp.h"

#include <QApplication>
#include <QMainWindow>
#include <QMdiArea>
#include <QMdiSubWindow>
#include <QResizeEvent>
#include <QWidget>
#include <QSpinBox>
#include <QDoubleSpinBox>
#include <QPushButton>
#include <QLabel>
#include <QFormLayout>
#include <QHBoxLayout>
#include <QVBoxLayout>
#include <QGroupBox>
#include <QPainter>
#include <QImage>
#include <QElapsedTimer>
#include <QDebug>
#include <algorithm>

static QColor tempToColor(double v, double vmin, double vmax) {
    double s = (v - vmin) / (vmax - vmin);
    s = std::clamp(s, 0.0, 1.0);
    double hue = (1.0 - s) * 240.0 / 360.0;
    return QColor::fromHsvF(hue, 1.0, 1.0);
}

class HeatmapWidget : public QWidget {
public:
    TemperatureField *field = nullptr;
    static constexpr double vmin = TemperatureField::top;
    static constexpr double vmax = TemperatureField::left;

    explicit HeatmapWidget(QWidget *p = nullptr) : QWidget(p) {
        setMinimumSize(400, 400);
    }

protected:
    void paintEvent(QPaintEvent *) override {
        QPainter p(this);
        p.fillRect(rect(), QColor(25, 25, 30));
        if (!field || field->nodeColumns() < 2 || field->nodeRows() < 2) return;

        const int m    = 12;
        const int barW = 22;
        const int gap  = 40;
        QRect imgRect(m, m,
                      width() - 2 * m - barW - gap,
                      height() - 2 * m - 26);
        if (imgRect.width() < 10 || imgRect.height() < 10) return;
        QRect barRect(width() - m - barW, imgRect.top(), barW, imgRect.height());

        const int nx = field->nodeColumns(), ny = field->nodeRows();
        const int W  = imgRect.width(), H = imgRect.height();

        QImage img(W, H, QImage::Format_RGB32);
        for (int py = 0; py < H; ++py) {
            double fy = double(py) / (H - 1) * (ny - 1);
            int i0 = std::min(int(fy), ny - 2);
            double ty = fy - i0;
            for (int px = 0; px < W; ++px) {
                double fx = double(px) / (W - 1) * (nx - 1);
                int j0 = std::min(int(fx), nx - 2);
                double tx = fx - j0;

                double v00 = field->at(i0, j0);
                double v01 = field->at(i0, j0 + 1);
                double v10 = field->at(i0 + 1, j0);
                double v11 = field->at(i0 + 1, j0 + 1);

                double v = (1 - ty) * ((1 - tx) * v00 + tx * v01)
                         +        ty  * ((1 - tx) * v10 + tx * v11);
                img.setPixel(px, py, tempToColor(v, vmin, vmax).rgb());
            }
        }
        p.drawImage(imgRect, img);

        if (nx - 1 <= 60 && ny - 1 <= 60) {
            p.setPen(QPen(QColor(0, 0, 0, 80), 1));
            for (int j = 0; j < nx; ++j) {
                int x = imgRect.left() + int(double(j) / (nx - 1) * (W - 1));
                p.drawLine(x, imgRect.top(), x, imgRect.bottom());
            }
            for (int i = 0; i < ny; ++i) {
                int y = imgRect.top() + int(double(i) / (ny - 1) * (H - 1));
                p.drawLine(imgRect.left(), y, imgRect.right(), y);
            }
        }
        p.setPen(QPen(Qt::white, 1));
        p.drawRect(imgRect.adjusted(0, 0, -1, -1));

        for (int y = 0; y < barRect.height(); ++y) {
            double t = vmax - (vmax - vmin) * double(y)
                              / std::max(1, barRect.height() - 1);
            p.setPen(tempToColor(t, vmin, vmax));
            p.drawLine(barRect.left() + 1, barRect.top() + y,
                       barRect.right() - 1, barRect.top() + y);
        }
        p.setPen(Qt::white);
        p.drawRect(barRect);
        p.setPen(QColor(235, 235, 235));
        p.drawText(barRect.right() + 4, barRect.top() + 10,
                   QString::number(vmax, 'g', 4));
        p.drawText(barRect.right() + 4, barRect.bottom(),
                   QString::number(vmin, 'g', 4));
    }
};

class MethodView : public QWidget {
public:
    MethodView(const QString &name, TemperatureField::Method method, QWidget *parent)
        : QWidget(parent), name_(name), method_(method) {
        auto *layout = new QVBoxLayout(this);
        info_ = new QLabel(this);
        info_->setWordWrap(true);
        layout->addWidget(info_);
        heatmap_ = new HeatmapWidget(this);
        layout->addWidget(heatmap_, 1);
        print_ = new QPushButton("Print nodal temperatures", this);
        layout->addWidget(print_);
        connect(print_, &QPushButton::clicked, this, [this] {
            qDebug().noquote() << QString("%1 nodal temperatures (%2 rows × %3 columns):")
                .arg(name_).arg(field_.nodeRows()).arg(field_.nodeColumns());
            for (int row = 0; row < field_.nodeRows(); ++row) {
                QString line;
                for (int column = 0; column < field_.nodeColumns(); ++column) {
                    line += QString("%1 ").arg(field_.at(row, column), 8, 'f', 3);
                }
                qDebug().noquote() << line;
            }
        });
    }

    void solve(int columns, int rows, double omega) {
        field_.reset(columns, rows);
        QElapsedTimer timer;
        timer.start();
        const auto result = field_.solve(method_, omega, 500000, 1e-3);
        const qint64 ms = timer.elapsed();

        using Status = TemperatureField::Status;
        const bool unstable = result.status == Status::Unstable;
        heatmap_->field = unstable ? nullptr : &field_;
        heatmap_->update();
        print_->setEnabled(!unstable);

        QString status;
        switch (result.status) {
        case Status::Converged:
            status = "Converged";
            break;
        case Status::IterationLimit:
            status = "Iteration limit reached";
            break;
        case Status::Unstable:
            status = "Jacobi is unstable at this relaxation factor for this mesh.";
            break;
        }

        info_->setText(QString("Mesh: %1 × %2 cells   |   Relaxation: %3\n"
                               "Iterations: %4   |   Time: %5 ms\n%6")
            .arg(columns).arg(rows).arg(omega, 0, 'f', 2)
            .arg(result.iterations).arg(ms).arg(status));
    }

private:
    QString name_;
    TemperatureField::Method method_;
    TemperatureField field_;
    QLabel *info_;
    HeatmapWidget *heatmap_;
    QPushButton *print_;
};

class ComparisonArea : public QMdiArea {
protected:
    void resizeEvent(QResizeEvent *event) override {
        QMdiArea::resizeEvent(event);
        tileSubWindows();
    }
};

class MainWindow : public QMainWindow {
public:
    MainWindow() {
        using Method = TemperatureField::Method;
        auto *central = new QWidget(this);
        auto *layout = new QVBoxLayout(central);
        setCentralWidget(central);

        auto *panel = new QGroupBox("Shared parameters", central);
        auto *form = new QFormLayout(panel);
        auto *columns = new QSpinBox(panel);
        columns->setRange(3, 300);
        columns->setValue(4);
        form->addRow("Horizontal cells", columns);

        auto *rows = new QSpinBox(panel);
        rows->setRange(3, 300);
        rows->setValue(4);
        form->addRow("Vertical cells", rows);

        auto *omega = new QDoubleSpinBox(panel);
        omega->setRange(0.01, 1.99);
        omega->setSingleStep(0.05);
        omega->setValue(1.0);
        form->addRow("Relaxation factor (ω)", omega);

        auto *run = new QPushButton("Solve both", panel);
        form->addRow(run);
        layout->addWidget(panel);

        setWindowTitle("Temperature Heatmap Comparison");
        resize(1100, 740);
        auto *comparison = new ComparisonArea;
        layout->addWidget(comparison, 1);

        const auto addMethod = [comparison](const QString &title, Method method) {
            auto *view = new MethodView(title, method, comparison);
            auto *subwindow = comparison->addSubWindow(view, Qt::WindowTitleHint);
            subwindow->setWindowTitle(title);
            subwindow->show();
            return view;
        };
        auto *gaussSeidel = addMethod("Gauss–Seidel", Method::GaussSeidel);
        auto *jacobi = addMethod("Jacobi", Method::Jacobi);

        const auto solveBoth = [=] {
            const int horizontalCells = columns->value();
            const int verticalCells = rows->value();
            const double relaxation = omega->value();
            gaussSeidel->solve(horizontalCells, verticalCells, relaxation);
            jacobi->solve(horizontalCells, verticalCells, relaxation);
        };
        connect(run, &QPushButton::clicked, this, solveBoth);
        solveBoth();
    }
};

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);
    MainWindow window;
    window.show();
    return app.exec();
}
