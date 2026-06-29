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
#include "mpi.h"

int main( int argc, char *argv[] )
{
    int rank, size, k, num, num_temp, n_temp, status;
    int *mark_temp;

    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);
    
    if(rank == 0)
    {
        if( argc != 3 )
        {
            printf("[ERROR] Incorrect Input.\n");
            printf("[FORMAT] ./a.out MAX_NUMBER(int) NUM_OF_PROCESSORS(1 to 32)\n");
        }
        else
        {
            int n; // largest number
            int p; // # of processors

            n = atoi(argv[1]);
            p = atoi(argv[2]);
            if(p < 1 || p > 32)
                print("[ERROR] We can only have 1 to 32 processors.");
                return 0;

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
            num = 2;

            
            // Marking multiples
            while(num <= max)
            {
                for(k = 1; k < size; k++)
                    MPI_Send(&num, 1, MPI_INT, k, k, MPI_COMM_WORLD);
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
    }
    else
    {
        for(k = 1; k < size; k++)
                    MPI_Recv(n_temp, 1, MPI_INT, k, k, MPI_COMM_WORLD,&status);
        for(k = 1; k < size; k++)
                    MPI_Recv(mark_temp, n_temp, MPI_INT, k, k, MPI_COMM_WORLD,&status);
        for(k = 1; k < size; k++)
                    MPI_Recv(&num_temp, 1, MPI_INT, k, k, MPI_COMM_WORLD,&status);
        int count = 0; // Used for the resulting calculation
        for(int i = 2; count < n_temp; i++)
        {
            count = num_temp * i;
        //   printf("[%d]: %d\n",num, count);
            if(count > n_temp)
                break;
            mark_temp[count-1] = 1;
        }
        // Now to find a new number to find multiple of
        // Must not be marked
        num_temp++;
        while(1)
        {
        // printf("num: %d\n", num);
            if(mark_temp[num-1] == 1)
                num++;
            else
                break;
        }
        for(k = 1; k < size; k++)
            MPI_send(mark_temp, n_temp, MPI_INT, 0, rank, MPI_COMM_WORLD,&status);
        for(k = 1; k < size; k++)
            MPI_Recv(&num_temp, 1, MPI_INT, 0, rank, MPI_COMM_WORLD,&status);
    }

    MPI_Finalize();
    return 0;
}
