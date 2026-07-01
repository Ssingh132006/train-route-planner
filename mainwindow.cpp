#include "mainwindow.h"
#include "ui_mainwindow.h"
#include <fstream>
#include <sstream>
#include <algorithm>

#include <QVBoxLayout>
#include <QHBoxLayout>
#include <QComboBox>
#include <QPushButton>
#include <QLabel>
#include <QWidget>
#include <QWheelEvent>
#include <QCompleter>

MainWindow::MainWindow(QWidget *parent)
    : QMainWindow(parent)
    , ui(new Ui::MainWindow)
{
    ui->setupUi(this);
    scene = new QGraphicsScene(this);

    mapItem = new QGraphicsSvgItem(":/india.svg");
    scene->addItem(mapItem);

    view = new QGraphicsView(scene, this);

    view->setRenderHint(QPainter::Antialiasing);
    view->setDragMode(QGraphicsView::ScrollHandDrag);

    setCentralWidget(view);
    view->setBackgroundBrush(QBrush(QColor(30, 30, 30)));

    int W = (int)(mapItem->boundingRect().width());;
    int H = (int)(mapItem->boundingRect().height());;
    mapItem->setPos(0, 0);

    std::ifstream locFile("C:/Users/ssing/Downloads/Metro Route Planner/trainPlanner/location.txt");
    std::string locLine;
    while(std::getline(locFile, locLine)){
        std::stringstream ss(locLine);
        std::string name, latStr, lonStr;
        std::getline(ss, name, ',');
        std::getline(ss, latStr, ',');
        std::getline(ss, lonStr, ',');

        trainMap.addStationData(name, std::stod(latStr), std::stod(lonStr), W, H);
    }
    locFile.close();

    std::ifstream edgeFile("C:/Users/ssing/Downloads/Metro Route Planner/trainPlanner/stations.txt");
    std::string edgeLine;
    while (std::getline(edgeFile, edgeLine)){
        std::stringstream ss(edgeLine);
        std::string src, dest, wtstr, delaystr;

        std::getline(ss, src, ',');
        std::getline(ss, dest, ',');
        std::getline(ss, wtstr, ',');
        std::getline(ss, delaystr, ',');

        int wt = std::stoi(wtstr);
        int delay = std::stoi(delaystr);

        trainMap.addEdge(src, dest, wt, delay);
    }
    edgeFile.close();

    for(auto const& pair : trainMap.getStations()) {
        StationData station = pair.second;
        QGraphicsEllipseItem* node = scene->addEllipse(station.X-3, station.Y-3, 6, 6, QPen(Qt::white), QBrush(QColor(28,98,148)));
        QGraphicsTextItem* label = scene->addText(QString::fromStdString(station.name));
        qreal textWidth = label->boundingRect().width();
        label->setPos(station.X - (textWidth / 2), station.Y + 1);
        label->setDefaultTextColor(Qt::white);
        QFont font("Arial", 6, QFont::Bold);
        label->setFont(font);
        node->setToolTip(QString::fromStdString(station.name));
    }

    QWidget *centralWidget = new QWidget(this);
    QHBoxLayout *mainLayout = new QHBoxLayout(centralWidget);

    QVBoxLayout *dashboardLayout = new QVBoxLayout();
    dashboardLayout->setAlignment(Qt::AlignTop);
    dashboardLayout->setSpacing(15);

    QLabel *title = new QLabel("ROUTE PLANNER", this);
    title->setStyleSheet("color: white; font-size: 20px; font-weight: bold; margin-bottom: 20px;");

    QString comboStyle =
        "QComboBox {"
            "border: 1px solid #555;"
            "border-radius: 5px;"
            "padding: 5px 10px;"
        "}";

    //Source Searchbox
    QLabel *lblSource = new QLabel("Source Station:", this);
    lblSource->setStyleSheet("color: lightgray;");
    sourceBox = new QComboBox(this);
    sourceBox->setEditable(true);
    sourceBox->setInsertPolicy(QComboBox::NoInsert);
    sourceBox->completer()->setCompletionMode(QCompleter::PopupCompletion);
    sourceBox->completer()->setFilterMode(Qt::MatchContains);
    sourceBox->setCurrentIndex(-1);
    sourceBox->setPlaceholderText("Search Station...");

    //Destination Searchbox
    QLabel *lblDest = new QLabel("Destination Station:", this);
    lblDest->setStyleSheet("color: lightgray;");
    destBox = new QComboBox(this);
    destBox->setEditable(true);
    destBox->setInsertPolicy(QComboBox::NoInsert);
    destBox->completer()->setCompletionMode(QCompleter::PopupCompletion);
    destBox->completer()->setFilterMode(Qt::MatchContains);
    destBox->setCurrentIndex(-1);
    destBox->setPlaceholderText("Search Station...");

    sourceBox->setStyleSheet(comboStyle);
    destBox->setStyleSheet(comboStyle);

    std::vector<std::string> names;
    for(auto const& pair : trainMap.getStations()) {
        names.push_back(pair.second.name);
    }

    std::sort(names.begin(), names.end());

    for(const std::string& name : names) {
        sourceBox->addItem(QString::fromStdString(name));
        destBox->addItem(QString::fromStdString(name));
    }

    QPushButton *btnStops = new QPushButton("Least Stops Route", this);
    QPushButton *btnBest = new QPushButton("Fastest Route (Best Case)", this);
    QPushButton *btnReliable = new QPushButton("Most Reliable Route", this);
    QPushButton *btnReset = new QPushButton("Reset Map", this);

    QString btnStyle = "QPushButton { background-color: #333; color: white; padding: 10px; border-radius: 18px; }"
                       "QPushButton:hover { background-color: #555; }";
    btnStops->setStyleSheet(btnStyle);
    btnBest->setStyleSheet(btnStyle);
    btnReliable->setStyleSheet(btnStyle);
    btnReset->setStyleSheet("background-color: #555; color: white; padding: 10px; border-radius: 18px;");

    connect(btnBest, &QPushButton::clicked, this, &MainWindow::onBestCaseClicked);
    connect(btnReliable, &QPushButton::clicked, this, &MainWindow::onReliableClicked);
    connect(btnStops, &QPushButton::clicked, this, &MainWindow::onLeastStopsClicked);
    connect(btnReset, &QPushButton::clicked, this, &MainWindow::onResetClicked);

    dashboardLayout->addWidget(title);
    dashboardLayout->addWidget(lblSource);
    dashboardLayout->addWidget(sourceBox);
    dashboardLayout->addWidget(lblDest);
    dashboardLayout->addWidget(destBox);
    dashboardLayout->addWidget(btnStops);
    dashboardLayout->addWidget(btnBest);
    dashboardLayout->addWidget(btnReliable);
    dashboardLayout->addWidget(btnReset);
    dashboardLayout->addWidget(btnReset);

    metricsLabel = new QLabel("Route Metrics will appear here.", this);
    metricsLabel->setStyleSheet("color: #4CAF50; font-size: 16px; font-weight: bold; margin-top: 20px;");
    dashboardLayout->addWidget(metricsLabel);

    mainLayout->addLayout(dashboardLayout, 2);
    mainLayout->addWidget(view, 8);

    QPushButton *btnExit = new QPushButton("✕", this);
    btnExit->setParent(view);
    btnExit->setStyleSheet("background-color: #ff4444; color: white; font-weight: bold; border-radius: 8px;");
    btnExit->setFixedSize(30, 30);
    connect(btnExit, &QPushButton::clicked, this, &MainWindow::close);

    QLabel *legendTitle = new QLabel("Delay Risk Scale (Minutes):", this);
    legendTitle->setStyleSheet("color: lightgray; margin-top: 10px;");
    dashboardLayout->addWidget(legendTitle);

    // The Gradient Box
    QFrame *gradientBox = new QFrame(this);
    gradientBox->setFixedHeight(20);
    gradientBox->setStyleSheet(
        "background: qlineargradient(x1:0, y1:0, x2:1, y2:0, "
        "stop:0 lime, stop:0.5 red, stop:1 black);"
        "border: 1px solid white;"
        "border-radius: 10px;"
        );
    dashboardLayout->addWidget(gradientBox);
    QHBoxLayout *labelsLayout = new QHBoxLayout();
    labelsLayout->addWidget(new QLabel("0m", this));
    labelsLayout->addWidget(new QLabel("60m", this), 0, Qt::AlignCenter);
    labelsLayout->addWidget(new QLabel("120m+", this), 0, Qt::AlignRight);
    dashboardLayout->addLayout(labelsLayout);

    setCentralWidget(centralWidget);
    setStyleSheet("background-color: #1e1e1e;");

    this->showFullScreen();

    int width = this->width();
    btnExit->move((int)(width*0.8) - 60 , 10);
}

void MainWindow::onResetClicked() {
    for (auto line : routeLines) {
        scene->removeItem(line);
        delete line;
    }
    routeLines.clear();
    metricsLabel->setText("Route Metrics will appear here.");
    sourceBox->setCurrentIndex(-1);
    destBox->setCurrentIndex(-1);
}

double MainWindow::calculateReliabilityIndex(const std::vector<std::string>& path) {
    if (path.size() <= 1) return 0.0;

    double totalDelay = 0;
    double totalTime = 0;
    for (size_t i = 0; i < path.size() - 1; ++i) {
        totalDelay += trainMap.getDelay(path[i], path[i+1]);
        totalTime += trainMap.getTravelTime(path[i], path[i+1]);
    }

    return (totalDelay / totalTime);
}

void MainWindow::wheelEvent(QWheelEvent *event) {
    view->setTransformationAnchor(QGraphicsView::AnchorUnderMouse);
    double scaleFactor = 1.15;
    if(event->angleDelta().y() > 0)
        view->scale(scaleFactor, scaleFactor);
    else
        view->scale(1.0 / scaleFactor, 1.0 / scaleFactor);
}

QColor MainWindow::getDelayColor(int delay) {
    if (delay <= 60){
        float ratio = (float)delay / 60.0f;
        int r = (int)(ratio * 255);
        int g = (int)((1.0f - ratio) * 255);
        return QColor(r, g, 0);
    } else {
        float ratio = std::min((float)(delay - 60) / 60.0f, 1.0f);
        int r = (int)((1.0f - ratio) * 255);
        return QColor(r, 0, 0);
    }
}

void MainWindow::onBestCaseClicked() {
    for (auto line : routeLines) {
        scene->removeItem(line);
        delete line;
    }
    routeLines.clear();

    std::string src = sourceBox->currentText().toStdString();
    std::string dest = destBox->currentText().toStdString();

    if (src == dest) return;

    std::vector<std::string> path = trainMap.findBestCaseRoute(src, dest);
    if(path.size() < 2) return;

    auto stations = trainMap.getStations();
    for (size_t i = 0; i < path.size() - 1; ++i) {
        StationData s1 = stations[path[i]];
        StationData s2 = stations[path[i+1]];

        int segmentDelay = trainMap.getDelay(path[i], path[i+1]);
        QPen routePen(getDelayColor(segmentDelay));
        routePen.setWidth(4);

        QGraphicsLineItem *line = scene->addLine(s1.X, s1.Y, s2.X, s2.Y, routePen);
        routeLines.push_back(line);
    }
    double reliability = calculateReliabilityIndex(path);
    int totalTime = 0;
    int totalDelay = 0;
    if(path.size() < 2){
        return;
    }
    int totalStops = path.size() - 1;
    for (size_t i = 0; i < path.size() - 1; ++i) {
        totalTime += trainMap.getTravelTime(path[i], path[i+1]);
        totalDelay += trainMap.getDelay(path[i], path[i+1]);
    }

    QString metricsText = QString("Stops: %1  |  Time: %2m  |  Avg Delay: %3m")
                              .arg(totalStops)
                              .arg(totalTime)
                              .arg(reliability * totalDelay, 0, 'f', 1);

    metricsLabel->setText(metricsText);
}

void MainWindow::onReliableClicked() {
    for (auto line : routeLines) {
        scene->removeItem(line);
        delete line;
    }
    routeLines.clear();

    std::string src = sourceBox->currentText().toStdString();
    std::string dest = destBox->currentText().toStdString();

    if (src == dest) return;

    std::vector<std::string> path = trainMap.findReliableRoute(src, dest);
    if(path.size() < 2) return;

    auto stations = trainMap.getStations();
    for (size_t i = 0; i < path.size() - 1; ++i) {
        StationData s1 = stations[path[i]];
        StationData s2 = stations[path[i+1]];

        int segmentDelay = trainMap.getDelay(path[i], path[i+1]);
        QPen routePen(getDelayColor(segmentDelay));
        routePen.setWidth(4);

        QGraphicsLineItem *line = scene->addLine(s1.X, s1.Y, s2.X, s2.Y, routePen);
        routeLines.push_back(line);
    }
    double reliability = calculateReliabilityIndex(path);
    int totalTime = 0;
    int totalDelay = 0;
    if(path.size() < 2){
        return;
    }
    int totalStops = path.size() - 1;
    for (size_t i = 0; i < path.size() - 1; ++i) {
        totalTime += trainMap.getTravelTime(path[i], path[i+1]);
        totalDelay += trainMap.getDelay(path[i], path[i+1]);
    }

    QString metricsText = QString("Stops: %1  |  Time: %2m  |  Avg Delay: %3m")
                              .arg(totalStops)
                              .arg(totalTime)
                              .arg(reliability * totalDelay, 0, 'f', 1);

    metricsLabel->setText(metricsText);
}

void MainWindow::onLeastStopsClicked() {
    for (auto line : routeLines) {
        scene->removeItem(line);
        delete line;
    }
    routeLines.clear();

    std::string src = sourceBox->currentText().toStdString();
    std::string dest = destBox->currentText().toStdString();

    if (src == dest) return;

    std::vector<std::string> path = trainMap.findLeastStops(src, dest);
    if (path.size() < 2) {
        metricsLabel->setText("No route found.");
        return;
    }

    auto stations = trainMap.getStations();
    for (size_t i = 0; i < path.size() - 1; ++i) {
        StationData s1 = stations[path[i]];
        StationData s2 = stations[path[i+1]];

        int segmentDelay = trainMap.getDelay(path[i], path[i+1]);
        QPen routePen(getDelayColor(segmentDelay));
        routePen.setWidth(4);

        QGraphicsLineItem *line = scene->addLine(s1.X, s1.Y, s2.X, s2.Y, routePen);
        routeLines.push_back(line);
    }
    double reliability = calculateReliabilityIndex(path);
    int totalTime = 0;
    int totalDelay = 0;
    for (size_t i = 0; i < path.size() - 1; ++i) {
        totalTime += trainMap.getTravelTime(path[i], path[i+1]);
        totalDelay += trainMap.getDelay(path[i], path[i+1]);
    }

    QString metricsText = QString("Stops: %1  |  Time: %2m  |  Avg Delay: %3m")
                              .arg(path.size() - 1)
                              .arg(totalTime)
                              .arg(reliability * totalDelay, 0, 'f', 1);

    metricsLabel->setText(metricsText);
}

MainWindow::~MainWindow()
{
    delete ui;
}
