#include <iostream>
#include <string>
#include <algorithm>
#include <cctype>

using namespace std;

int main() {
    string sS = "banana";

    cout << count(sS.begin(), sS.end(), 'a') << endl;
    // 3

    reverse(sS.begin(), sS.end());
    cout << sS << endl;
    // "ananab"

    transform(sS.begin(), sS.end(), sS.begin(), ::toupper);
    cout << sS << endl;
    // "ANANAB"

    sort(sS.begin(), sS.end());
    cout << sS << endl;
    // "AAABNN"

    return 0;
}
