/*
    Jeremiah Richard
    12/6/2023
    Assignment5-6
    Problem 3

    This program is suppose to show the timing of 
    all MPI communication with different processors
*/

#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include "mpi.h"

int main(argc,argv)
int argc;
char *argv[];
{
    int myid, size, arr_size;
    int *array;
    int *buffer_recv;
    clock_t start, end;
    double cpu_time_used;

    printf("What size should the array be? ");
    scanf("%d",&arr_size);

    array = (int *)malloc( arr_size * sizeof(int) );
    buffer_recv = (int *)malloc( arr_size * sizeof(int) );
    for(int i = 0; i < arr_size;i++)
        array[i] = i;

    MPI_Init(&argc,&argv);
    MPI_Comm_rank(MPI_COMM_WORLD,&myid);
    MPI_Comm_size(MPI_COMM_WORLD, &size);
    for(int i = 0; i < arr_size; i++)
        printf("Original [Proc %d] [%d]: %d", myid, i, array[i]);

    // Track clocking
    start = clock();
    MPI_Alltoall(array,1,MPI_INT,buffer_recv,1,MPI_INT,MPI_COMM_WORLD);
    end = clock();

    // Calculate and print final array
    cpu_time_used = ((double) (end - start));
    printf("Time: %lf", cpu_time_used);
    for(int i = 0; i < arr_size; i++)
        printf("Final [Proc %d] [%d]: %d", myid, i, buffer_recv[i]);
        
    MPI_Finalize();
    free(array);
    free(buffer_recv);
    return 0;

}