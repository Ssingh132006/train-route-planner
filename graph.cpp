#include "graph.h"
#include <queue>
#include <algorithm>
#include <climits>

void Graph::addStationData(std::string name,double lat,double lon,int W,int H){
    StationData sd;
    sd.name = name;
    sd.lat = lat;
    sd.lon = lon;
    double min_lon = 68.0, max_lon = 98.0;
    double min_lat = 6.5, max_lat = 38.0;
    sd.X = (int)(((lon - min_lon) / (max_lon - min_lon)) * W);
    sd.Y = (int)(H - (((lat - min_lat) / (max_lat - min_lat)) * H));
    stations[name] = sd;
}

bool Graph::hasStation(std::string station) {
    return adjList.find(station) != adjList.end();
}

void Graph::addEdge(std::string src, std::string dest, int wt, int delay){
    adjList[src].push_back({dest,wt,delay});
    adjList[dest].push_back({src,wt,delay});
}

void Graph::printGraph(){
    for (auto const& pair : adjList) {
        std::cout << pair.first << " connects to: ";
        for (auto const& edge : pair.second) {
            std::cout << "[" << edge.dest << ", " << edge.time << " mins] ";
        }
        std::cout << "\n";
    }
}

vector<string> Graph::findLeastStops(std::string start, std::string dest){
    if (adjList.find(start) == adjList.end() || adjList.find(dest) == adjList.end()) {
        std::cout << "Error: One or both stations do not exist in the network.\n";
        return {};
    }
    std::queue<std::string> q;
    std::unordered_map<std::string, bool> vis;
    std::unordered_map<std::string, std::string> par;

    q.push(start);
    vis[start] = true;
    bool found = false;

    while(!q.empty()){
        std::string vertex = q.front();
        q.pop();

        if(vertex == dest){
            found = true; break;
        }

        for(auto const& edge : adjList[vertex]){
            std::string child = edge.dest;
            if(!vis[child]){
                vis[child] = true;
                par[child] = vertex;
                q.push(child);
            }
        }
    }
    if(!found){
        std::cout << "No route found between " << start << " and " << dest << ".\n";
        return {};
    }
    std::vector<std::string> path;
    std::string v = dest;
    while(v != start){
        path.push_back(v);
        v = par[v];
    }
    path.push_back(start);
    std::reverse(path.begin(),path.end());

    std::cout << "\n Route with Least Stops \n";
    for (int i = 0; i < path.size(); ++i) {
        std::cout << path[i];
        if(i != path.size() - 1){
            std::cout << " -> ";
        } 
    }
    std::cout << "\nTotal stops: " << path.size() - 1 << "\n";
    return path;
}

vector<string> Graph::findBestCaseRoute(std::string start, std::string dest){
    if(adjList.find(start) == adjList.end() || adjList.find(dest) == adjList.end()){
        std::cout << "Error: One or both stations do not exist in the network.\n";
        return {};
    }

    std::priority_queue<std::pair<int, std::string>, std::vector<std::pair<int, std::string>>, std::greater<std::pair<int, std::string>>> pq;
    std::unordered_map<std::string, int> total_time;
    std::unordered_map<std::string, std::string> par;

    for(auto const& pair : adjList){
        total_time[pair.first] = INT_MAX;
    }

    total_time[start] = 0;
    pq.push({0,start});

    while(!pq.empty()){
        int curr_time = pq.top().first;
        std::string curr_station = pq.top().second;
        pq.pop();

        if(curr_time > total_time[curr_station]) continue;
        if(curr_station == dest) break;

        for(auto const& edge : adjList[curr_station]){
            std::string next_station = edge.dest;
            int travel_time = edge.time;
            if(total_time[curr_station] + travel_time < total_time[next_station]){
                total_time[next_station] = total_time[curr_station] + travel_time;
                par[next_station] = curr_station;

                pq.push({total_time[next_station],next_station});
            }
        }
    }

    if(total_time[dest] == INT_MAX){
        std::cout << "No route found between " << start << " and " << dest << ".\n";
        return {};
    }

    std::vector<std::string> path;
    std::string st = dest;

    while (st != start) {
        path.push_back(st);
        st = par[st];
    }
    path.push_back(start);
    std::reverse(path.begin(), path.end());

    std::cout << "\n Fastest Route (Dijkstra) \n";
    for (int i = 0; i < path.size(); ++i) {
        std::cout << path[i];
        if (i != path.size() - 1){
            std::cout << " -> ";
        } 
    }
    std::cout << "\nTotal Travel Time: " << total_time[dest] << " minutes\n";
    return path;
}

vector<string> Graph::findReliableRoute(std::string start, std::string dest){
    if(adjList.find(start) == adjList.end() || adjList.find(dest) == adjList.end()){
        std::cout << "Error: One or both stations do not exist in the network.\n";
        return {};
    }

    std::priority_queue<std::pair<int, std::string>, std::vector<std::pair<int, std::string>>, std::greater<std::pair<int, std::string>>> pq;
    std::unordered_map<std::string, int> total_time;
    std::unordered_map<std::string, std::string> par;

    for(auto const& pair : adjList){
        total_time[pair.first] = INT_MAX;
    }

    total_time[start] = 0;
    pq.push({0,start});

    while(!pq.empty()){
        int curr_time = pq.top().first;
        std::string curr_station = pq.top().second;
        pq.pop();

        if(curr_time > total_time[curr_station]) continue;
        if(curr_station == dest) break;

        for(auto const& edge : adjList[curr_station]){
            std::string next_station = edge.dest;
            int travel_time = edge.time + edge.delay;
            if(total_time[curr_station] + travel_time < total_time[next_station]){
                total_time[next_station] = total_time[curr_station] + travel_time;
                par[next_station] = curr_station;

                pq.push({total_time[next_station],next_station});
            }
        }
    }

    if(total_time[dest] == INT_MAX){
        std::cout << "No route found between " << start << " and " << dest << ".\n";
        return {};
    }

    std::vector<std::string> path;
    std::string st = dest;

    while (st != start) {
        path.push_back(st);
        st = par[st];
    }
    path.push_back(start);
    std::reverse(path.begin(), path.end());

    std::cout << "\n Fastest Route (Dijkstra) \n";
    for (int i = 0; i < path.size(); ++i) {
        std::cout << path[i];
        if (i != path.size() - 1){
            std::cout << " -> ";
        } 
    }
    std::cout << "\nTotal Travel Time: " << total_time[dest] << " minutes\n";
    return path;
}

int Graph::getTravelTime(std::string src, std::string dest) {
    for (auto const& edge : adjList[src]) {
        if (edge.dest == dest) return edge.time;
    }
    return 0;
}

int Graph::getDelay(std::string src, std::string dest) {
    for (auto const& edge : adjList[src]) {
        if (edge.dest == dest) return edge.delay;
    }
    return 0;
}



