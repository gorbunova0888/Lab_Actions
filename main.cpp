#include <iostream>
using namespace std;

int main() {
    double a, b;
    if (!(cin >> a >> b)) return 1;
    
    double area = a + b;
    double perimeter = 2 * (a + b);
    
    cout << area << endl;
    cout << perimeter << endl;
    
    return 0;
}
