#ifndef MAINWINDOW_H
#define MAINWINDOW_H

#include <QMainWindow>
#include <QGraphicsScene>
#include <QGraphicsView>
#include <QGraphicsSvgItem>
#include <QComboBox>
#include <QLabel>
#include "graph.h"
#include <QVBoxLayout>
#include <QHBoxLayout>
#include <QComboBox>
#include <QPushButton>
#include <QLabel>
#include <QWheelEvent>
#include <QWidget>

QT_BEGIN_NAMESPACE
namespace Ui {
class MainWindow;
}
QT_END_NAMESPACE

class MainWindow : public QMainWindow
{
    Q_OBJECT

public:
    explicit MainWindow(QWidget *parent = nullptr);
    ~MainWindow() override;

private slots:
    void onBestCaseClicked();
    void onReliableClicked();
    void onLeastStopsClicked();
    void onResetClicked();

private:
    std::vector<QGraphicsLineItem*> routeLines;
    QComboBox *sourceBox;
    QComboBox *destBox;
    QLabel *metricsLabel;
    QColor getDelayColor(int delay);
    double calculateReliabilityIndex(const std::vector<std::string>& path);

private:
    Ui::MainWindow *ui;
    QGraphicsScene *scene;
    QGraphicsView *view;
    QGraphicsSvgItem *mapItem;
    Graph trainMap;

protected:
    void wheelEvent(QWheelEvent *event) override;
};
#endif // MAINWINDOW_H
