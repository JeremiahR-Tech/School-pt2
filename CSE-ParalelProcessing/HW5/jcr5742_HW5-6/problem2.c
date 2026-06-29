/*
    Jeremiah Richard
    12/6/2023
    Assignment5-6
    Problem 2

    This program is suppose to replicate the
    Simpson's Rule to calculate pi
*/

#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "mpi.h"

int main(argc,argv)
int argc;
char *argv[];
{
    int a = 0, b = 1, n, myid, numprocs, i, done = 0;
    double PI25DT = 3.141592653589793238462643;
    double mypi, pi, width, sum, x;

    printf("How many intervals? ");
    scanf("%d",&n);

    printf("How many processors? ");
    scanf("%d",&numprocs);

    MPI_Init(&argc,&argv);
    MPI_Comm_rank(MPI_COMM_WORLD,&myid);

    // CALCULATION: 4 / (1+x^2) = f(x)
    // 1/3n[f(0) - f(1) + SUM(0-1): (4)]

    while (!done)
    {
        if (myid == 0)
        {
            printf("Enter the number of intervals");
            scanf("%d",&n);
        }
        MPI_Bcast(&n, 1, MPI_INT, 0, MPI_COMM_WORLD);
        if (n == 0) break;
        width = 1.0 / (double) n;
        sum = 0.0;

        for (i = myid + 1; i <= n; i += numprocs)
        {
            x = width * ((double)i - 0.5);
            sum += 4.0 / (1.0 + x*x);
        }
        mypi = width* sum;
        MPI_Reduce(&mypi, &pi, 1, MPI_DOUBLE, MPI_SUM, 0, MPI_COMM_WORLD);
        if (myid == 0)
            printf("pi is approximately %.16f, Error is %.16f\n",pi, fabs(pi - PI25DT));       
    } 

    MPI_Finalize();
    return 0;

}