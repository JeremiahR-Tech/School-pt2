/*
    Jeremiah Richard
    12/6/2023
    Assignment5-6
    Problem 1_a

    This program is suppose to replicate the
    sieve of Eratosthenes used in class using
    a MPI that sends and receive routines.
*/

#include <stdio.h>
#include <stdlib.h>
#include <math.h>

int main( int argc, char *argv[] )
{
    if( argc != 3 )
    {
        printf("[ERROR] Incorrect Input.\n");
        printf("[FORMAT] ./a.out MAX_NUMBER(int) NUM_OF_PROCESSORS\n");
    }
    else
    {
        int n; // largest number
        int p; // # of processors

        n = atoi(argv[1]);
        p = atoi(argv[2]);

        // Now it's time for the sieve
        // Intializing array of marked array
        int* mark = (int*)malloc( n * sizeof(int) );

        for(int i = 0; i < n; i++)
        {
            mark[i] = 0;
        }

        // Actual algorithm to be parallelized
        double max_d = n;
        max_d = sqrt( n );
        int max = max_d;
        int num = 2;

        // Marking multiples
        while(num <= max)
        {
            // Checking multiples
            int count = 0; // Used for the resulting calculation
            for(int i = 2; count < n; i++)
            {
                count = num * i;
             //   printf("[%d]: %d\n",num, count);
                if(count > n)
                    break;
                mark[count-1] = 1;
            }
            // Now to find a new number to find multiple of
            // Must not be marked
            num++;
            while(1)
            {
               // printf("num: %d\n", num);
                if(mark[num-1] == 1)
                    num++;
                else
                    break;
            }
        }

        // Now every prime number is understood if they're zero in the mark array
        for(int i = 0; i < n;i++)
        {
            printf("[%d]: %d\n", i+1, mark[i]);
        }
  

    }

    return 0;
}
