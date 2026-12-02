#include <fstream>
#include <iostream>
#include <vector>
#include <map>

using namespace std;

int main(int argc, char** argv) {
    ifstream f("input.txt");
    map<char, int> s = {{'r', 0}, {'o', 1}, {'y',2}, {'g',3}, {'b',4}, {'v',5}};
    vector<char> v;
    int result = 0;

    char ch;
    while (f >> ch) {
        if (s.count(ch)) {
            v.push_back(ch);
        }
    }

    vector<char> v2 = v;
    char curr = 'r';

    for (int n = 0; n < v.size(); n++) {
        int rr = 0;
        int br = 0;
        for (int r = 0; r < v2.size(); r++) {
            if (v2[r] == '0') {
                continue;
            }
            if (s[curr] == s[v2[r]]) {
                if ((int)s.size() > br) {
                    br = s.size();
                    rr = r;
                }
            } else if (s[v2[r]] < s[curr]) {
                int h = s.size() - (s[curr] - s[v2[r]]);
                if (h > br) {
                    br = h;
                    rr = r;
                }
            } else {
                int k = s[v2[r]] - s[curr];
                if (k > br) {
                    br = k;
                    rr = r;
                }
            }
        }
        curr = v2[rr];
        v2[rr] = '0';
        result += br;
    }
    cout << result;
}