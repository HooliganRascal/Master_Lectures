#include <QApplication>
#include <QMainWindow>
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
#include <QVector>
#include <QElapsedTimer>
#include <QDebug>
#include <algorithm>
#include <cmath>

class TemperatureField {
public:
    int nx = 4, ny = 4;
    QVector<double> T;

    const double tTop    = 50.0;
    const double tBottom = 50.0;
    const double tLeft   = 100.0;
    const double tRight  = 100.0;
    const double tInit   = 75.0;

    inline int idx(int i, int j) const { return i * nx + j; }

    void init() {
        T = QVector<double>(nx * ny, tInit);
        for (int j = 0; j < nx; ++j) { T[idx(0, j)] = tTop; T[idx(ny - 1, j)] = tBottom; }
        for (int i = 0; i < ny; ++i) { T[idx(i, 0)] = tLeft; T[idx(i, nx - 1)] = tRight; }
        // 四角同时属于两类边界 → 取均值
        T[idx(0, 0)]         = 0.5 * (tTop + tLeft);
        T[idx(0, nx - 1)]    = 0.5 * (tTop + tRight);
        T[idx(ny - 1, 0)]    = 0.5 * (tBottom + tLeft);
        T[idx(ny - 1, nx - 1)] = 0.5 * (tBottom + tRight);
    }

    // ω = 1.0 即 Gauss-Seidel；ω ∈ (1,2) 为 SOR 加速
    int solve(double omega, int maxIter, double tol) {
        int it = 0;
        for (; it < maxIter; ++it) {
            double maxDiff = 0.0;
            for (int i = 1; i < ny - 1; ++i) {
                for (int j = 1; j < nx - 1; ++j) {
                    double gs = 0.25 * (T[idx(i - 1, j)] + T[idx(i + 1, j)]
                                      + T[idx(i, j - 1)] + T[idx(i, j + 1)]);
                    double old = T[idx(i, j)];
                    double nv  = old + omega * (gs - old);   // 就地更新
                    T[idx(i, j)] = nv;
                    maxDiff = std::max(maxDiff, std::fabs(nv - old));
                }
            }
            if (maxDiff < tol) { ++it; break; }
        }
        return it;
    }
};

// ==================== 温度 → 颜色（蓝→青→绿→黄→红）====================
static QColor tempToColor(double v, double vmin, double vmax) {
    double s = (v - vmin) / (vmax - vmin);
    s = std::clamp(s, 0.0, 1.0);
    double hue = (1.0 - s) * 240.0 / 360.0;   // 240°(蓝) → 0°(红)
    return QColor::fromHsvF(hue, 1.0, 1.0);
}

// ==================== 云图控件 ====================
class HeatmapWidget : public QWidget {
public:
    TemperatureField *field = nullptr;
    double vmin = 50.0, vmax = 100.0;

    explicit HeatmapWidget(QWidget *p = nullptr) : QWidget(p) {
        setMinimumSize(400, 400);
    }

protected:
    void paintEvent(QPaintEvent *) override {
        QPainter p(this);
        p.fillRect(rect(), QColor(25, 25, 30));
        if (!field || field->nx < 2 || field->ny < 2) return;

        const int m    = 12;
        const int barW = 22;
        const int gap  = 40;
        QRect imgRect(m, m,
                      width() - 2 * m - barW - gap,
                      height() - 2 * m - 26);
        if (imgRect.width() < 10 || imgRect.height() < 10) return;
        QRect barRect(width() - m - barW, imgRect.top(), barW, imgRect.height());

        const int nx = field->nx, ny = field->ny;
        const int W  = imgRect.width(), H = imgRect.height();

        // ---------- 双线性插值生成图像 ----------
        QImage img(W, H, QImage::Format_RGB32);
        for (int py = 0; py < H; ++py) {
            double fy = double(py) / (H - 1) * (ny - 1);
            int i0 = std::min(int(fy), ny - 2);
            double ty = fy - i0;
            for (int px = 0; px < W; ++px) {
                double fx = double(px) / (W - 1) * (nx - 1);
                int j0 = std::min(int(fx), nx - 2);
                double tx = fx - j0;

                double v00 = field->T[field->idx(i0,     j0    )];
                double v01 = field->T[field->idx(i0,     j0 + 1)];
                double v10 = field->T[field->idx(i0 + 1, j0    )];
                double v11 = field->T[field->idx(i0 + 1, j0 + 1)];

                double v = (1 - ty) * ((1 - tx) * v00 + tx * v01)
                         +        ty  * ((1 - tx) * v10 + tx * v11);
                img.setPixel(px, py, tempToColor(v, vmin, vmax).rgb());
            }
        }
        p.drawImage(imgRect, img);

        // ---------- 网格线（网格不太密时） ----------
        if (nx <= 60 && ny <= 60) {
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

        // ---------- 色标 ----------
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

// ==================== 主窗口 ====================
class MainWindow : public QMainWindow {
public:
    MainWindow(QWidget *parent = nullptr) : QMainWindow(parent) {
        auto *central = new QWidget(this);
        auto *hbox = new QHBoxLayout(central);

        // ---- 控制面板 ----
        auto *panel = new QGroupBox("参数", central);
        panel->setFixedWidth(250);
        auto *vbox = new QVBoxLayout(panel);

        nxSpin = new QSpinBox(panel);
        nxSpin->setRange(3, 300);
        nxSpin->setValue(4);

        nySpin = new QSpinBox(panel);
        nySpin->setRange(3, 300);
        nySpin->setValue(4);

        omegaSpin = new QDoubleSpinBox(panel);
        omegaSpin->setRange(1.0, 1.99);
        omegaSpin->setSingleStep(0.05);
        omegaSpin->setValue(1.0);
        omegaSpin->setToolTip("1.0 = Gauss-Seidel；>1 为 SOR 加速");

        auto *form = new QFormLayout;
        form->addRow("横向网格 nx:", nxSpin);
        form->addRow("纵向网格 ny:", nySpin);
        form->addRow("松弛因子 ω:", omegaSpin);
        vbox->addLayout(form);

        auto *runBtn  = new QPushButton("计算并显示云图", panel);
        auto *dumpBtn = new QPushButton("输出温度矩阵到控制台", panel);
        vbox->addWidget(runBtn);
        vbox->addWidget(dumpBtn);

        infoLabel = new QLabel("就绪", panel);
        infoLabel->setWordWrap(true);
        vbox->addWidget(infoLabel);
        vbox->addStretch();

        // ---- 云图 ----
        heat = new HeatmapWidget(central);

        hbox->addWidget(panel);
        hbox->addWidget(heat, 1);
        setCentralWidget(central);
        resize(1000, 720);
        setWindowTitle("温度云图 — Gauss-Seidel");

        connect(runBtn,  &QPushButton::clicked, this, [this]{ run(); });
        connect(dumpBtn, &QPushButton::clicked, this, [this]{ dumpMatrix(); });

        run();
    }

private:
    TemperatureField field;
    HeatmapWidget *heat;
    QSpinBox *nxSpin, *nySpin;
    QDoubleSpinBox *omegaSpin;
    QLabel *infoLabel;

    void run() {
        field.nx = nxSpin->value();
        field.ny = nySpin->value();
        field.init();

        const double omega = omegaSpin->value();
        const int    maxIter = 500000;
        const double tol     = 1e-7;

        QElapsedTimer timer; timer.start();
        int it = field.solve(omega, maxIter, tol);
        qint64 ms = timer.elapsed();

        heat->field = &field;
        heat->update();

        bool converged = (it < maxIter);
        infoLabel->setText(QString("网格: %1 × %2\n迭代: %3 次\n耗时: %4 ms\n%5")
            .arg(field.nx).arg(field.ny).arg(it).arg(ms)
            .arg(converged ? "状态: 已收敛" : "状态: 未收敛(达迭代上限)"));
    }

    void dumpMatrix() {
        qDebug().noquote() << QString("温度矩阵 (%1 x %2):").arg(field.ny).arg(field.nx);
        for (int i = 0; i < field.ny; ++i) {
            QString line;
            for (int j = 0; j < field.nx; ++j)
                line += QString("%1 ").arg(field.T[field.idx(i, j)], 8, 'f', 3);
            qDebug().noquote() << line;
        }
    }
};

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);
    MainWindow w;
    w.show();
    return app.exec();
}
