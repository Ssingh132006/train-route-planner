#pragma once
#include <iostream>
#include <vector>
#include <string>
#include<utility>
#include <unordered_map>
using namespace std;

struct StationData{
    string name;
    double lat,lon;
    int X,Y;
};

struct Edge{
    string dest;
    int time;
    int delay;
};

class Graph{
private:
    unordered_map<string, vector<Edge>> adjList;
    unordered_map<string,StationData> stations;
public:
    bool hasStation(string station);

    void addEdge(string src, string dest, int wt, int delay);
    void printGraph();

    vector<string> findLeastStops(string start, string dest);
    vector<string> findBestCaseRoute(string start, string dest);
    vector<string> findReliableRoute(string start, string dest);

    void addStationData(string name,double lat,double lon,int W,int H);
    unordered_map<string,StationData> getStations(){
        return stations;
    }

    int getTravelTime(string src, string dest);
    int getDelay(string src, string dest);
};