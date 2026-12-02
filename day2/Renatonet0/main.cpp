#include <fstream>
#include <iostream>
#include <vector>
#include <map>

using namespace std;

int main(int argc, char** argv) {
    ifstream f("input.txt");
    map<char, int> s = {{'r', 0}, {'o', 1}, {'y',2}, {'g',3}, {'b',4}, {'v',5}};
    vector<char> v = {'r'};
    int result = 0;

    char ch;
    while (f >> ch) {
        if (s.count(ch)) {
            v.push_back(ch);
        }
    }

    for (int n = 0; n < v.size() - 1; n++) {
        if (s[v[n+1]] == s[v[n]]) {
            result += s.size();
        } else if (s[v[n+1]] < s[v[n]]) {
            result += s.size() - ((s[v[n]] - s[v[n+1]]) % s.size());
        } else {
            result += s[v[n+1]] - s[v[n]];
        }
    }
    cout << result;
}