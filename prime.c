#include <cs50.h>
#include <stdio.h>

bool prime(int number);

int main(void)
{
    int min;
    do
    {
        min = get_int("Minimum: ");
    }
    while (min < 1);

    int max;
    do
    {
        max = get_int("Maximum: ");
    }
    while (min >= max);

    for (int i = min; i <= max; i++)
    {
        if (prime(i))
        {
            printf("%i\n", i);
        }
    }
}

bool prime(int number)
{
    // 2 only even prime
    if (number == 2)
    {
        return true;
    }
    // impossible prime number
    if (number % 2 == 0 || number == 1)
    {
        return false;
    }
    for (int i = 3; i < number; i++)
    {
        if ( number % i == 0)
        {
            return false;
        }
    }
    return true;
}









