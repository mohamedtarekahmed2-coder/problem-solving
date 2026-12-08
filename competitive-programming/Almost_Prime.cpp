#include <iostream>
#include <vector>
using namespace std;
void fast_io()
{
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
}

void solve()
{
    int num; 
    cin >> num;
    vector<int> prime_divisors_count(num + 1, 0);
    for (int i = 2; i < prime_divisors_count.size(); i++)
    {
        if (prime_divisors_count[i] == 0)
        {
            for (int j = 2; i * j < prime_divisors_count.size(); j++)
            {
                prime_divisors_count[i * j]++;
            }
        }
    }
    int answer = 0;
    for (int i = 0; i < prime_divisors_count.size(); i++)
    {
        if (prime_divisors_count[i] == 2) answer++;
    }
    cout << answer << '\n';
}

int main()
{
    fast_io();

    int test_cases = 1;
    // cin >> test_cases;
    while (test_cases--)
    {
        solve();
    }
    return 0;
}