#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
using ll = long long;

int main()
{
    ll number, position;
    cin >> number >> position;
    vector<ll> divisors;
    for (ll i = 1; i * i <= number; i++)
    {
        if (number % i == 0)
        {
            divisors.push_back(i);
            if (i != number / i)
            {
                divisors.push_back(number / i);
            }
        }
    }
    sort(divisors.begin(), divisors.end());
    if (position <= divisors.size())
        cout << divisors[position - 1] << '\n';
    else
        cout << -1 << '\n';
    return 0;
}