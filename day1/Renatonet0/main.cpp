#include <fstream>
#include <iostream>
#include <map>

using namespace std;

int main(int argc, char** argv) {
    ifstream f("input.txt");
    map<int, int> l;

    int i;
    while (f >> i) {
        if (!l.count(i)) {
            l[i] = 1;
        } else {
            l[i]++;
        }
    }
    int a = 0, b = 0, c = 0;
    int ar = 0, br = 0, cr = 0;

    for (auto& p: l ) {
        if (p.second < ar or ar == 0) {
            c = b;
            cr = br;
            b = a;
            br = ar;
            ar = p.second;
            a = p.first;
        } else if (p.second < br or br == 0) {
            c = b;
            cr = br;
            br = p.second;
            b = p.first;
        } else if (p.second < cr or cr == 0) {
            cr = p.second;
            c = p.first;
        }
    }
    cout << a*b*c;
}